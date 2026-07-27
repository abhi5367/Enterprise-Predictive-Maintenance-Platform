import os
import json
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
import joblib

# Dataset URL from UCI Repository
UCI_DATA_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00601/ai4i2020.csv"
DATASET_FILENAME = "ai4i2020.csv"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DATASET_PATH = os.path.join(DATA_DIR, DATASET_FILENAME)
MODELS_DIR = os.path.join(BASE_DIR, "models")

XGB_MODEL_PATH = os.path.join(MODELS_DIR, "xgb_model.json")
ISO_MODEL_PATH = os.path.join(MODELS_DIR, "isolation_forest.joblib")
SCALER_PATH = os.path.join(MODELS_DIR, "scaler.joblib")
METRICS_PATH = os.path.join(MODELS_DIR, "metrics.json")

# Real industrial features available in the UCI AI4I dataset
FEATURES = [
    "Air_temperature_K",
    "Process_temperature_K",
    "Rotational_speed_rpm",
    "Torque_Nm",
    "Tool_wear_min"
]
TARGET = "Machine_failure"

def get_dataset():
    """Download or load local dataset from the data directory."""
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(DATASET_PATH):
        print("📥 Downloading UCI AI4I 2020 Dataset from UCI Repository...")
        df = pd.read_csv(UCI_DATA_URL)
        df.to_csv(DATASET_PATH, index=False)
        print(f"✅ Downloaded and saved as {DATASET_PATH}")
    else:
        print(f"📁 Loading local file: {DATASET_PATH}")
        df = pd.read_csv(DATASET_PATH)

    rename_map = {
        "Air temperature [K]": "Air_temperature_K",
        "Process temperature [K]": "Process_temperature_K",
        "Rotational speed [rpm]": "Rotational_speed_rpm",
        "Torque [Nm]": "Torque_Nm",
        "Tool wear [min]": "Tool_wear_min",
        "Machine failure": "Machine_failure"
    }
    df = df.rename(columns=rename_map)
    df[TARGET] = df[TARGET].astype(int)

    return df


def _get_train_test_split():
    """Return a deterministic train/test split for model evaluation artifacts."""
    df = get_dataset()
    X = df[FEATURES]
    y = df[TARGET]
    return train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )


def models_exist() -> bool:
    """Check whether all serialized model artifacts are present."""
    return all(
        os.path.exists(path)
        for path in (XGB_MODEL_PATH, ISO_MODEL_PATH, SCALER_PATH, METRICS_PATH)
    )


def save_trained_models(iso_model, xgb_model, scaler, metrics: dict) -> None:
    """Persist trained models, scaler, and evaluation metrics to disk."""
    os.makedirs(MODELS_DIR, exist_ok=True)
    xgb_model.save_model(XGB_MODEL_PATH)
    joblib.dump(iso_model, ISO_MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)
    with open(METRICS_PATH, "w", encoding="utf-8") as metrics_file:
        json.dump(metrics, metrics_file, indent=2)


def load_trained_models():
    """
    Load serialized models from the models/ folder.
    Trains and saves artifacts first if they do not exist yet.
    """
    if not models_exist():
        print("Model artifacts not found. Training pipeline and saving to models/ ...")
        return train_ml_pipeline(persist=True)

    xgb_model = XGBClassifier()
    xgb_model.load_model(XGB_MODEL_PATH)
    iso_model = joblib.load(ISO_MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)

    with open(METRICS_PATH, encoding="utf-8") as metrics_file:
        metrics = json.load(metrics_file)

    _, X_test, _, y_test = _get_train_test_split()
    return iso_model, xgb_model, scaler, X_test, y_test, metrics


def train_ml_pipeline(persist: bool = False):
    """
    Train ML models using strict Train/Test splitting to prevent data leakage.
    Returns:
        - models (iso, xgb, scaler)
        - test data split (X_test, y_test)
        - performance metrics dict
    """
    X_train, X_test, y_train, y_test = _get_train_test_split()

    scaler = StandardScaler()
    X_train_scaled = pd.DataFrame(
        scaler.fit_transform(X_train), columns=FEATURES, index=X_train.index
    )
    X_test_scaled = pd.DataFrame(
        scaler.transform(X_test), columns=FEATURES, index=X_test.index
    )

    # --- 2. UNSUPERVISED ANOMALY DETECTION (Isolation Forest) ---
    # Trained purely on training features
    iso_model = IsolationForest(
        n_estimators=200,
        contamination=0.035,  # ~3.5% failure rate in AI4I dataset
        random_state=42,
    )
    iso_model.fit(X_train_scaled)

    # --- 3. SUPERVISED FAILURE CLASSIFICATION (XGBoost) ---
    # Handle severe class imbalance (few failures vs. many healthy records)
    scale_pos_weight = (len(y_train) - sum(y_train)) / sum(y_train)

    xgb_model = XGBClassifier(
        n_estimators=150,
        max_depth=5,
        learning_rate=0.05,
        objective="binary:logistic",
        scale_pos_weight=scale_pos_weight,  # Handles class imbalance
        random_state=42,
        eval_metric="logloss",
    )
    xgb_model.fit(X_train_scaled, y_train)

    # --- 4. EVALUATION ON UNSEEN TEST DATA ONLY ---
    y_pred = xgb_model.predict(X_test_scaled)
    y_prob = xgb_model.predict_proba(X_test_scaled)[:, 1]

    metrics = {
        "Accuracy": float(accuracy_score(y_test, y_pred)),
        "Precision": float(precision_score(y_test, y_pred)),
        "Recall": float(recall_score(y_test, y_pred)),
        "F1-Score": float(f1_score(y_test, y_pred)),
        "ROC-AUC": float(roc_auc_score(y_test, y_prob)),
    }

    if persist:
        save_trained_models(iso_model, xgb_model, scaler, metrics)

    return iso_model, xgb_model, scaler, X_test, y_test, metrics


if __name__ == "__main__":
    print("\n--- Starting Phase 2 ML Pipeline Execution ---")
    iso, xgb, scaler, X_te, y_te, metrics = train_ml_pipeline(persist=True)
    
    print("\n📊 Model Performance Metrics on Unseen Test Data:")
    for metric_name, value in metrics.items():
        print(f"  • {metric_name:<10}: {value * 100:.2f}%")

MAX_TOOL_LIFE_MIN = 240.0  # Safe operational limit in the UCI dataset

#RUL CALCULATION FUNCTION


def calculate_rul(tool_wear: float, torque: float, rot_speed: float) -> dict:
    """
    Calculate Remaining Useful Life (RUL) and stress-adjusted degradation rate.
    
    Parameters:
        tool_wear (float): Cumulative tool wear in minutes.
        torque (float): Torque in Nm.
        rot_speed (float): Rotational speed in RPM.
        
    Returns:
        dict: RUL in minutes, percentage, degradation factor, and estimated remaining safe cycles.
    """
    # Baseline remaining tool wear
    remaining_min = max(0.0, MAX_TOOL_LIFE_MIN - tool_wear)
    
    # Stress Factor: Higher Torque and RPM increase wear rate above baseline (1.0)
    # Baseline torque (~40 Nm) and speed (~1500 RPM)
    torque_stress = max(0.5, torque / 40.0)
    speed_stress = max(0.5, rot_speed / 1500.0)
    stress_factor = torque_stress * speed_stress
    
    # Adjusted Remaining Useful Life (in operational minutes)
    adjusted_rul_min = remaining_min / stress_factor if stress_factor > 0 else remaining_min
    rul_percentage = (adjusted_rul_min / MAX_TOOL_LIFE_MIN) * 100.0
    rul_percentage = max(0.0, min(100.0, rul_percentage))
    
    # Convert to estimated operating hours (assuming continuous operation)
    estimated_hours_left = adjusted_rul_min / 60.0
    
    return {
        "rul_minutes": round(adjusted_rul_min, 1),
        "rul_percentage": round(rul_percentage, 1),
        "estimated_hours": round(estimated_hours_left, 1),
        "stress_factor": round(stress_factor, 2)
    }


def classify_failure_type(tool_wear: float, air_temp: float, proc_temp: float, rot_speed: float, torque: float) -> str:
    """Deterministic rule-based failure type classification.

    Rules (applied in order):
    - Tool wear > 200 -> 'TWF'
    - Temp delta < 8.6 K and RPM < 1380 -> 'HDF'
    - Power > 9000 W -> 'PWF'  (power approximated from torque*omega)
    - Tool_wear * torque > 11000 -> 'OSF'

    Returns a short code string or 'UNSPECIFIED' if no rule matches.
    """
    # Rule 1: Tool Wear Failure
    if tool_wear > 200.0:
        return "TWF"

    # Rule 2: High/Low Delta Temp Failure (HDF)
    temp_delta = abs(proc_temp - air_temp)
    if temp_delta < 8.6 and rot_speed < 1380:
        return "HDF"

    # Rule 3: Power-based failure (approximate)
    # Convert RPM to rad/s: omega = rpm * 2*pi/60
    omega = rot_speed * 2.0 * np.pi / 60.0
    power_w = torque * omega
    if power_w > 9000.0:
        return "PWF"

    # Rule 4: Over-stress failure
    if (tool_wear * torque) > 11000.0:
        return "OSF"

    return "UNSPECIFIED"


FAILURE_LABELS = {
    "TWF": "Tool Wear Failure (TWF)",
    "HDF": "Heat Dissipation Failure (HDF)",
    "PWF": "Power Failure (PWF)",
    "OSF": "Overstrain Failure (OSF)",
    "RNF": "Random Operational Failure (RNF)",
    "UNSPECIFIED": "Healthy / Low Risk",
}


def diagnose_failure_type(air_temp, proc_temp, rot_speed, torque, tool_wear, fail_prob):
    """
    Physics & Engineering Rule Engine with Hard Safety Overrides.
    """
    # 1. Calculate Physical Features first
    power_watts = torque * (rot_speed * (2 * np.pi / 60))
    temp_delta = proc_temp - air_temp
    overstrain_val = tool_wear * torque
    
    scores = {
        "TWF": 0.0,
        "HDF": 0.0,
        "PWF": 0.0,
        "OSF": 0.0,
        "RNF": 0.0
    }
    
    # Tool Wear Failure (TWF): Wear > 200 min
    if tool_wear >= 200:
        scores["TWF"] = 100.0
        
    # Heat Dissipation Failure (HDF): Temp Delta < 8.6 K & Speed < 1380 RPM
    if temp_delta < 8.6 and rot_speed < 1380:
        scores["HDF"] = 90.0
        
    # Power Failure (PWF): Mechanical Power < 3500 W or > 9000 W (HARD OVERRIDE)
    if power_watts < 3500 or power_watts > 9000:
        scores["PWF"] = 95.0
        
    # Overstrain Failure (OSF): Wear x Torque > 11000
    if overstrain_val > 11000:
        scores["OSF"] = 92.0

    primary_cause = max(scores, key=scores.get)
    
    # If a hard physics rule was breached, flag it immediately!
    if scores[primary_cause] > 0.0:
        failure_map = {
            "TWF": "Tool Wear Failure (TWF)",
            "HDF": "Heat Dissipation Failure (HDF)",
            "PWF": "Power Failure (PWF)",
            "OSF": "Overstrain Failure (OSF)",
            "RNF": "Random Failure (RNF)"
        }
        return failure_map[primary_cause], scores

    # Only trust "No Failure" if failure probability is truly low AND no physical limits were breached
    if fail_prob < 0.35:
        return "No Failure", {"TWF": 0.0, "HDF": 0.0, "PWF": 0.0, "OSF": 0.0, "RNF": 0.0}
        
    return "Random Failure (RNF)", scores
