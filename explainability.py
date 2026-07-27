import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap
import xgboost as xgb


def _get_shap_values(model, input_df):
    """Compute local SHAP values for one row using XGBoost pred_contribs."""
    booster = model.get_booster()
    dmatrix = xgb.DMatrix(input_df, feature_names=input_df.columns.tolist())
    contribs = booster.predict(dmatrix, pred_contribs=True)

    values = contribs[0, :-1]
    base_val = float(contribs[0, -1])
    return values, base_val


def get_shap_waterfall_plot(model, input_df):
    """Generate a SHAP waterfall plot for a single prediction."""
    plt.close("all")

    values, base_val = _get_shap_values(model, input_df)

    clean_exp = shap.Explanation(
        values=np.array(values, dtype=float),
        base_values=base_val,
        data=np.array(input_df.iloc[0].values, dtype=float),
        feature_names=input_df.columns.tolist(),
    )

    fig, _ = plt.subplots(figsize=(8, 4))
    shap.plots.waterfall(clean_exp, show=False)

    plt.title("Sensor Contribution to Predicted Failure Risk", fontsize=12, pad=15)
    plt.tight_layout()

    return fig
