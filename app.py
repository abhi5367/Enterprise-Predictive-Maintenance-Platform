import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from backend import (
    FEATURES,
    analyze_machine,
    build_diagnosis_dataframe,
    build_sensor_dict,
    generate_maintenance_pdf,
    get_operational_status,
    get_shap_waterfall_plot,
    load_trained_models,
)
from ui import (
    glass_container,
    inject_global_styles,
    render_hero,
    render_section_heading,
    render_sidebar_header,
    style_gauge_figure,
    style_plotly_figure,
)

st.set_page_config(
    page_title="Enterprise Predictive Maintenance",
    page_icon="⚙️",
    layout="wide",
)

inject_global_styles()
render_hero()


@st.cache_resource
def load_trained_models_cached():
    return load_trained_models()


iso_model, xgb_model, scaler, X_test, y_test, metrics = load_trained_models_cached()

render_sidebar_header()

air_temp = st.sidebar.slider("Air Temperature [K]", 295.0, 305.0, 300.0, 0.1)
proc_temp = st.sidebar.slider("Process Temperature [K]", 305.0, 315.0, 310.0, 0.1)
rot_speed = st.sidebar.slider("Rotational Speed [rpm]", 1100, 2860, 1500, 10)
torque = st.sidebar.slider("Torque [Nm]", 10.0, 75.0, 40.0, 0.1)
tool_wear = st.sidebar.slider("Tool Wear [min]", 0, 240, 100, 1)

analysis = analyze_machine(
    iso_model, xgb_model, scaler, air_temp, proc_temp, rot_speed, torque, tool_wear
)
input_data = analysis["input_data"]
scaled_input = analysis["scaled_input"]
fail_prob = analysis["fail_prob"]
health_index = analysis["health_index"]
primary_diag = analysis["primary_diag"]
diag_scores = analysis["diag_scores"]
is_anomaly = analysis["is_anomaly"]
rul_info = analysis["rul_info"]

with glass_container():
    render_section_heading(
        "Live Operational Snapshot",
        "High-level machine health indicators updated from the current simulation inputs.",
    )
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Predicted Failure Risk", f"{fail_prob * 100:.1f}%")
    col2.metric("Machine Health Index", f"{health_index:.1f} / 100")
    col3.metric("Anomaly Status", "ANOMALY DETECTED" if is_anomaly else "NORMAL", delta_color="inverse")
    col4.metric("Tool Wear", f"{tool_wear} / 240 min")
    col5.metric(
        "Remaining Useful Life (RUL)",
        f"{rul_info['rul_minutes']} min",
        delta=f"{rul_info['estimated_hours']} hrs left",
    )

st.divider()

tab1, tab2, tab3 = st.tabs(["📊 Model Performance", "🔮 Live Inference Engine", "📁 Dataset Explorer"])

with tab1:
    with glass_container():
        render_section_heading(
            "Model Evaluation on Unseen Test Data (2,000 Industrial Records)",
            "Metrics calculated on the testing set to guarantee zero data leakage.",
        )

        m_col1, m_col2, m_col3, m_col4 = st.columns(4)
        m_col1.metric("Accuracy", f"{metrics['Accuracy'] * 100:.2f}%")
        m_col2.metric("Precision", f"{metrics['Precision'] * 100:.2f}%")
        m_col3.metric("Recall", f"{metrics['Recall'] * 100:.2f}%")
        m_col4.metric("F1-Score", f"{metrics['F1-Score'] * 100:.2f}%")

    with glass_container():
        render_section_heading(
            "Feature Importance (Gini Gain)",
            "Which sensor signals contribute most strongly to predicted machine failure.",
        )
        importances = xgb_model.feature_importances_
        fig_imp = style_plotly_figure(
            px.bar(
                x=importances,
                y=FEATURES,
                orientation="h",
                labels={"x": "Feature Importance / Gain", "y": "Sensor Feature"},
                title="Sensor Feature Drivers of Machine Failure",
                color=importances,
                color_continuous_scale="Viridis",
            )
        )
        st.plotly_chart(fig_imp, use_container_width=True)

with tab2:
    with glass_container():
        render_section_heading(
            "Real-Time Operational Decision Support",
            "Automated status guidance based on current risk, health index, and root-cause diagnosis.",
        )

        status_level, status_message = get_operational_status(fail_prob, health_index, primary_diag)
        if status_level == "critical":
            st.error(status_message)
        elif status_level == "warning":
            st.warning(status_message)
        elif status_level == "watch":
            st.info(status_message)
        else:
            st.success(status_message)

    with glass_container():
        render_section_heading(
            "Physics-Aware Root Cause Breakdown",
            "Rule-based failure interpretation layered on top of model inference.",
        )

        diag_col1, diag_col2 = st.columns([1, 2])

        with diag_col1:
            st.markdown("**Primary Machine Diagnosis:**")
            st.info(f"👉 **{primary_diag}**")

            st.markdown("##### Failure Type Rules:")
            st.caption("• **HDF:** Heat Dissipation (Temp Delta < 8.6K & Low Speed)")
            st.caption("• **PWF:** Power Out of Bounds (Power <3500W or >9000W)")
            st.caption("• **OSF:** Mechanical Overstrain (Tool Wear x Torque > 11000)")
            st.caption("• **TWF:** Critical Tool Wear Failure (>200 min)")
            st.caption("• **RNF:** Random Operational Failure Risk")

        with diag_col2:
            fig_diag = style_plotly_figure(
                px.bar(
                    build_diagnosis_dataframe(diag_scores),
                    x="Risk Weight",
                    y="Failure Mode",
                    orientation="h",
                    title="Physics Failure Risk Weights",
                    color="Risk Weight",
                    color_continuous_scale="Reds",
                )
            )
            st.plotly_chart(fig_diag, use_container_width=True)

    with glass_container():
        render_section_heading(
            "Tool Degradation & RUL Forecast",
            "Stress-adjusted remaining useful life projection for the active tool state.",
        )

        rul_col1, rul_col2 = st.columns([1, 2])

        with rul_col1:
            st.metric("Adjusted RUL (Minutes)", f"{rul_info['rul_minutes']} min")
            st.metric("Estimated Safe Run Time", f"{rul_info['estimated_hours']} Hours")
            st.metric("Operating Stress Multiplier", f"{rul_info['stress_factor']}x baseline")

        with rul_col2:
            fig_rul = style_gauge_figure(
                go.Figure(
                    go.Indicator(
                        mode="gauge+number",
                        value=rul_info["rul_percentage"],
                        domain={"x": [0, 1], "y": [0, 1]},
                        title={"text": "Remaining Tool Life Capacity (%)"},
                        gauge={
                            "axis": {"range": [0, 100]},
                            "bar": {"color": "#2a9d8f" if rul_info["rul_percentage"] > 30 else "#e63946"},
                            "steps": [
                                {"range": [0, 20], "color": "#f8d7da"},
                                {"range": [20, 50], "color": "#fff3cd"},
                                {"range": [50, 100], "color": "#d1e7dd"},
                            ],
                        },
                    )
                )
            )
            st.plotly_chart(fig_rul, use_container_width=True)

    with glass_container():
        render_section_heading(
            "Local Prediction Explanation (SHAP Attribution)",
            "Understand why the model predicted the current failure risk level for these exact sensor parameters.",
        )

        try:
            shap_fig = get_shap_waterfall_plot(xgb_model, scaled_input)
            st.pyplot(shap_fig)
        except Exception as e:
            st.error(f"Could not render SHAP plot: {e}")

    with glass_container():
        render_section_heading(
            "Automated Maintenance Work Order",
            "Generate a formal PDF audit report and work order for shop floor technicians.",
        )

        pdf_col1, pdf_col2 = st.columns([2, 1])

        with pdf_col1:
            machine_id_input = st.text_input("Asset ID Tag:", value="CNC-SPINDLE-042")

        with pdf_col2:
            st.markdown("##")

            sensor_dict = build_sensor_dict(air_temp, proc_temp, rot_speed, torque, tool_wear)
            pdf_bytes = generate_maintenance_pdf(
                machine_id=machine_id_input,
                fail_prob=fail_prob,
                health_index=health_index,
                diagnosis=primary_diag,
                rul_info=rul_info,
                sensor_values=sensor_dict,
            )

            st.download_button(
                label="📥 Download Maintenance PDF",
                data=pdf_bytes,
                file_name=f"Work_Order_{machine_id_input}.pdf",
                mime="application/pdf",
            )

    with glass_container():
        render_section_heading(
            "Live Torque vs. Speed Working Envelope",
            "Current operational state overlaid on industrial baseline data.",
        )

        fig_env = style_plotly_figure(
            px.scatter(
                X_test,
                x="Rotational_speed_rpm",
                y="Torque_Nm",
                color=y_test.map({0: "Healthy", 1: "Failure"}),
                color_discrete_map={"Healthy": "#2a9d8f", "Failure": "#e63946"},
                opacity=0.4,
                title="Current Operational State Overlaid on Industrial Baseline Data",
            )
        )

        fig_env.add_trace(
            go.Scatter(
                x=[rot_speed],
                y=[torque],
                mode="markers",
                marker=dict(size=18, color="yellow", symbol="star", line=dict(width=2, color="black")),
                name="Current Simulated Machine",
            )
        )

        st.plotly_chart(fig_env, use_container_width=True)

with tab3:
    with glass_container():
        render_section_heading(
            "UCI AI4I 2020 Dataset Sample",
            "Preview of unseen test records used for model evaluation and exploration.",
        )
        st.dataframe(X_test.assign(Failure=y_test).head(100), use_container_width=True)
