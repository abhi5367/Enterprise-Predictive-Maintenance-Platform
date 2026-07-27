"""Backend orchestration for the predictive maintenance platform."""

from __future__ import annotations

from typing import Any

import pandas as pd

from data_pipeline import FEATURES, calculate_rul, diagnose_failure_type, load_trained_models
from explainability import get_shap_waterfall_plot
from pdf_generator import generate_pdf_report

__all__ = [
    "FEATURES",
    "analyze_machine",
    "build_diagnosis_dataframe",
    "build_input_data",
    "build_sensor_dict",
    "generate_maintenance_pdf",
    "get_operational_status",
    "get_shap_waterfall_plot",
    "load_trained_models",
    "load_pipeline",
    "scale_input_data",
]


def load_pipeline():
    """Load cached trained models and evaluation artifacts."""
    return load_trained_models()


def scale_input_data(scaler, input_df: pd.DataFrame) -> pd.DataFrame:
    """Apply the persisted feature scaler to a single inference row."""
    scaled_values = scaler.transform(input_df)
    return pd.DataFrame(scaled_values, columns=FEATURES, index=input_df.index)


def build_input_data(
    air_temp: float,
    proc_temp: float,
    rot_speed: float,
    torque: float,
    tool_wear: float,
) -> pd.DataFrame:
    """Format a single machine observation for model inference."""
    return pd.DataFrame(
        [[air_temp, proc_temp, rot_speed, torque, tool_wear]],
        columns=FEATURES,
    )


def analyze_machine(
    iso_model,
    xgb_model,
    scaler,
    air_temp: float,
    proc_temp: float,
    rot_speed: float,
    torque: float,
    tool_wear: float,
) -> dict[str, Any]:
    """Run ML inference, physics diagnosis, anomaly detection, and RUL estimation."""
    input_data = build_input_data(air_temp, proc_temp, rot_speed, torque, tool_wear)
    scaled_input = scale_input_data(scaler, input_data)

    fail_prob = float(xgb_model.predict_proba(scaled_input)[0][1])
    health_index = max(0.0, min(100.0, (1.0 - fail_prob) * 100.0))
    primary_diag, diag_scores = diagnose_failure_type(
        air_temp, proc_temp, rot_speed, torque, tool_wear, fail_prob
    )

    return {
        "input_data": input_data,
        "scaled_input": scaled_input,
        "fail_prob": fail_prob,
        "health_index": health_index,
        "primary_diag": primary_diag,
        "diag_scores": diag_scores,
        "anomaly_score": float(iso_model.decision_function(scaled_input)[0]),
        "is_anomaly": iso_model.predict(scaled_input)[0] == -1,
        "rul_info": calculate_rul(tool_wear, torque, rot_speed),
    }


def get_operational_status(fail_prob: float, health_index: float, primary_diag: str) -> tuple[str, str]:
    """Return Streamlit alert level and message for the current machine state."""
    if fail_prob >= 0.65 or health_index < 45:
        return (
            "critical",
            f"🚨 **CRITICAL STATUS:** High risk of failure! Primary Root Cause: **{primary_diag}**",
        )
    if fail_prob >= 0.35 or health_index < 65:
        return (
            "warning",
            f"⚠️ **WARNING STATUS:** Machine showing elevated stress. Primary Root Cause: **{primary_diag}**",
        )
    if fail_prob >= 0.15 or health_index < 80:
        return ("watch", "👀 **WATCH STATUS:** Slight operating deviation detected. System stable.")
    return ("healthy", "✅ **HEALTHY STATUS:** Machine operating within safe parameters.")


def build_sensor_dict(
    air_temp: float,
    proc_temp: float,
    rot_speed: float,
    torque: float,
    tool_wear: float,
) -> dict[str, str]:
    """Build formatted sensor telemetry for PDF export."""
    return {
        "Air Temperature": f"{air_temp} K",
        "Process Temperature": f"{proc_temp} K",
        "Rotational Speed": f"{rot_speed} RPM",
        "Torque": f"{torque} Nm",
        "Tool Wear": f"{tool_wear} min",
    }


def build_diagnosis_dataframe(diag_scores: dict[str, float]) -> pd.DataFrame:
    """Convert diagnosis score mapping into a chart-friendly dataframe."""
    return pd.DataFrame(
        {
            "Failure Mode": list(diag_scores.keys()),
            "Risk Weight": list(diag_scores.values()),
        }
    )


def generate_maintenance_pdf(
    machine_id: str,
    fail_prob: float,
    health_index: float,
    diagnosis: str,
    rul_info: dict[str, float],
    sensor_values: dict[str, str],
) -> bytes:
    """Generate the maintenance work-order PDF."""
    return generate_pdf_report(
        machine_id=machine_id,
        fail_prob=fail_prob,
        health_index=health_index,
        diagnosis=diagnosis,
        rul_info=rul_info,
        sensor_values=sensor_values,
    )
