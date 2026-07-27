<div align="center">

<!-- Banner: replace with your own hero image -->
<!-- ![Enterprise Predictive Maintenance Banner](assets/banner.png) -->

# ⚙️ Enterprise Predictive Maintenance Platform

### *AI-powered industrial machine health monitoring with explainable ML, physics diagnostics, and automated maintenance workflows.*

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![XGBoost](https://img.shields.io/badge/XGBoost-2.0%2B-01B8AA?style=for-the-badge)](https://xgboost.readthedocs.io/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3%2B-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)
[![UCI Dataset](https://img.shields.io/badge/Dataset-AI4I%202020-0066CC?style=for-the-badge)](https://archive.ics.uci.edu/ml/datasets/AI4I+2020+Predictive+Maintenance+Dataset)

**Real-time failure prediction · Anomaly detection · RUL forecasting · SHAP explainability · PDF work orders**

[Features](#-key-features) ·
[Screenshots](#-screenshots) ·
[Architecture](#-architecture) ·
[Installation](#-installation) ·
[Usage](#-usage) ·
[Roadmap](#-roadmap) ·
[Contributing](#-contributing)

</div>

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Problem Statement](#-problem-statement)
- [Key Features](#-key-features)
- [Model Performance](#-model-performance)
- [Technology Stack](#-technology-stack)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Screenshots](#-screenshots)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [How It Works](#-how-it-works)
- [Design Considerations](#-design-considerations)
- [Roadmap](#-roadmap)
- [Troubleshooting](#-troubleshooting)
- [FAQ](#-faq)
- [Contributing](#-contributing)
- [Acknowledgements](#-acknowledgements)
- [License](#-license)

---

## 🌐 Overview

The **Enterprise Predictive Maintenance Platform** is a production-style analytics application that simulates real-time machine health monitoring for industrial equipment. Built on the [UCI AI4I 2020 Predictive Maintenance Dataset](https://archive.ics.uci.edu/ml/datasets/AI4I+2020+Predictive+Maintenance+Dataset), it combines supervised classification, unsupervised anomaly detection, physics-based failure diagnosis, and model explainability into a single interactive command center.

The platform is designed for **maintenance engineers**, **reliability teams**, **data scientists**, and **operations leaders** who need actionable insights — not just predictions — to reduce downtime, prevent catastrophic failures, and optimize maintenance scheduling.

> **Built for impact:** End-to-end ML pipeline · Cached model artifacts · Glassmorphism UI · Zero data leakage evaluation · Explainable AI

---

## 🎯 Problem Statement

Unplanned machine downtime in manufacturing can cost thousands of dollars per minute. Traditional reactive maintenance responds only after failure occurs, while scheduled maintenance may replace components too early or too late.

This project addresses that gap by:

| Challenge | Solution in This Platform |
|-----------|---------------------------|
| Predicting failures before they happen | Binary XGBoost classifier with class-imbalance handling |
| Detecting abnormal operating patterns | Isolation Forest anomaly detection |
| Explaining *why* a machine is at risk | SHAP waterfall attribution plots |
| Identifying root failure modes | Physics rule engine (TWF, HDF, PWF, OSF, RNF) |
| Estimating remaining tool life | Stress-adjusted RUL calculation |
| Communicating findings to technicians | Automated PDF maintenance work orders |

### Real-World Applications

- CNC spindle and milling machine monitoring
- Predictive maintenance in smart factories (Industry 4.0)
- Condition-based maintenance (CBM) decision support
- Reliability engineering dashboards and audit reporting
- ML capstone demonstration for hiring pipelines

---

## ✨ Key Features

### 🤖 Machine Learning Engine

| Feature | Description |
|---------|-------------|
| **Binary Failure Prediction** | XGBoost model estimates machine failure probability from 5 sensor features |
| **Anomaly Detection** | Isolation Forest flags statistically unusual operating conditions |
| **Feature Scaling** | `StandardScaler` persisted and applied consistently at train & inference time |
| **Model Caching** | Trained artifacts saved to `models/` — no retraining on every app reload |
| **Strict Evaluation** | 80/20 stratified train/test split with metrics computed only on unseen data |

### 🧠 Explainability & Diagnostics

| Feature | Description |
|---------|-------------|
| **SHAP Waterfall Plots** | Local feature attribution for each live prediction |
| **Physics Rule Engine** | Hard safety overrides for Tool Wear, Heat Dissipation, Power, and Overstrain failures |
| **Root-Cause Breakdown** | Weighted failure-mode chart with primary diagnosis label |
| **Operational Status Tiers** | Critical · Warning · Watch · Healthy decision bands |

### ⏱️ Reliability Analytics

| Feature | Description |
|---------|-------------|
| **Remaining Useful Life (RUL)** | Stress-adjusted tool life estimate in minutes and hours |
| **Health Index** | Normalized 0–100 machine health score |
| **Working Envelope Plot** | Live torque vs. speed overlay on historical baseline data |
| **Interactive Simulator** | Sidebar sliders for real-time what-if analysis |

### 🖥️ User Experience

| Feature | Description |
|---------|-------------|
| **Vision Pro Glassmorphism UI** | Frosted glass panels, aurora gradients, premium dark theme |
| **Three-Tab Dashboard** | Model Performance · Live Inference · Dataset Explorer |
| **PDF Work Orders** | One-click downloadable maintenance reports via `fpdf2` |
| **Responsive Layout** | Wide Streamlit layout optimized for engineering workstations |

---

## 📊 Model Performance

Metrics evaluated on the **held-out 20% test set** (~2,000 records) with zero training data leakage:

| Metric | Score |
|--------|------:|
| **Accuracy** | 95.80% |
| **Precision** | 44.03% |
| **Recall** | 86.76% |
| **F1-Score** | 58.42% |
| **ROC-AUC** | 97.50% |

> **Note:** Precision is lower due to severe class imbalance (~3.5% failure rate). The model is tuned to **maximize recall** — catching failures early is prioritized over avoiding false alarms, which aligns with industrial safety requirements.

---

## 🛠 Technology Stack

| Layer | Technologies |
|-------|-------------|
| **Frontend** | Streamlit, custom CSS glassmorphism (`ui.py`), Plotly |
| **ML / AI** | XGBoost, scikit-learn (Isolation Forest, StandardScaler) |
| **Explainability** | SHAP, XGBoost `pred_contribs`, Matplotlib |
| **Data** | Pandas, NumPy, UCI AI4I 2020 CSV |
| **Persistence** | joblib, JSON model artifacts |
| **Reporting** | fpdf2 (PDF work order generation) |
| **Runtime** | Python 3.10+ |

<p align="center">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/XGBoost-01B8AA?style=flat-square" alt="XGBoost"/>
  <img src="https://img.shields.io/badge/SHAP-000000?style=flat-square" alt="SHAP"/>
  <img src="https://img.shields.io/badge/Plotly-3D4F71?style=flat-square&logo=plotly&logoColor=white" alt="Plotly"/>
  <img src="https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white" alt="Pandas"/>
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=flat-square&logo=scikit-learn&logoColor=white" alt="Scikit-Learn"/>
</p>

---

## 🏗 Architecture

```mermaid
flowchart TB
    subgraph Data Layer
        UCI[(UCI AI4I 2020 Dataset)]
        DATA[data/ai4i2020.csv]
        UCI --> DATA
    end

    subgraph Training Pipeline["data_pipeline.py"]
        SPLIT[Stratified Train/Test Split]
        SCALE[StandardScaler Fit]
        XGB[XGBoost Classifier]
        ISO[Isolation Forest]
        SAVE[Save models/ artifacts]
        DATA --> SPLIT --> SCALE
        SCALE --> XGB
        SCALE --> ISO
        XGB --> SAVE
        ISO --> SAVE
    end

    subgraph Model Store["models/"]
        M1[xgb_model.json]
        M2[isolation_forest.joblib]
        M3[scaler.joblib]
        M4[metrics.json]
    end

    SAVE --> M1 & M2 & M3 & M4

    subgraph Runtime["Streamlit App"]
        APP[app.py]
        UI[ui.py - Glassmorphism Theme]
        BE[backend.py]
        APP --> UI
        APP --> BE
    end

    M1 & M2 & M3 & M4 --> BE

    subgraph Inference
        SIM[Sidebar Sensor Simulator]
        PRED[Failure Probability]
        ANOM[Anomaly Score]
        PHYS[Physics Diagnosis]
        RUL[RUL Estimator]
        SHAP[SHAP Waterfall]
        PDF[PDF Work Order]
    end

    BE --> SIM --> PRED & ANOM & PHYS & RUL & SHAP & PDF
```

### Inference Workflow

```
Sensor Inputs → StandardScaler → XGBoost (fail_prob) + Isolation Forest (anomaly)
                      ↓
              Physics Rule Engine (TWF/HDF/PWF/OSF/RNF)
                      ↓
         Health Index · RUL · Status Tier · SHAP · PDF Export
```

---

## 📁 Project Structure

```
Predictive-Maintenance-System/
│
├── app.py                  # Streamlit dashboard (UI entry point)
├── main.py                 # Backward-compatible entry shim
├── backend.py              # Inference orchestration & business logic glue
├── data_pipeline.py        # Training, evaluation, model save/load
├── explainability.py       # SHAP waterfall plot generation
├── pdf_generator.py        # Maintenance work-order PDF builder
├── ui.py                   # Glassmorphism CSS & UI helpers
├── requirements.txt        # Python dependencies
│
├── .streamlit/
│   └── config.toml         # Streamlit theme & server settings
│
├── data/
│   └── ai4i2020.csv        # UCI dataset (auto-downloaded if missing)
│
├── models/                 # Serialized ML artifacts (auto-generated)
│   ├── xgb_model.json
│   ├── isolation_forest.joblib
│   ├── scaler.joblib
│   └── metrics.json
│
└── assets/                # Banner, screenshots, demo media (optional)
```

---

## 🖼 Screenshots

| Dashboard Overview | Live Inference Engine |
|:--:|:--:|
| ![Dashboard](assets/Screenshot 2026-07-27 224605.png) | ![Inference](assets/Screenshot 2026-07-27 224623.png) |
| *Live operational snapshot & KPI metrics* | *Status alerts, diagnosis, RUL gauge, SHAP plot* |

| Model Performance | PDF Work Order |
|:--:|:--:|
| ![Performance](assets/Screenshot 2026-07-27 224636.png) | ![PDF](assets/Screenshot 2026-07-27 224652.png) |
| *Test-set metrics, anomaly score, working envelope* | *Downloadable maintenance report export* |

---

## 💻 Installation

### Prerequisites

- **Python 3.10+**
- **pip** (or conda)
- **Git**
- ~500 MB disk space (dataset + models + virtual environment)

### Windows

```powershell
# Clone the repository
git clone https://github.com/YOUR_USERNAME/predictive-maintenance-system.git
cd predictive-maintenance-system

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# (Optional) Pre-train and cache models
python data_pipeline.py

# Launch the dashboard
streamlit run app.py
```

### macOS / Linux

```bash
git clone https://github.com/YOUR_USERNAME/predictive-maintenance-system.git
cd predictive-maintenance-system

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
python data_pipeline.py          # optional — trains on first app run otherwise
streamlit run app.py
```

### Verify Installation

```bash
python -c "from data_pipeline import load_trained_models; print('OK:', load_trained_models()[5]['Accuracy'])"
```

Expected output (approximate):

```
OK: 0.958
```

---

## ⚙ Configuration

### Streamlit Theme (`.streamlit/config.toml`)

| Setting | Value | Purpose |
|---------|-------|---------|
| `base` | `dark` | Dark mode foundation |
| `primaryColor` | `#64D2FF` | Accent cyan (Vision Pro palette) |
| `headless` | `false` | Auto-open browser on launch |
| `gatherUsageStats` | `false` | Disable Streamlit telemetry |

### Sensor Feature Ranges (Simulator)

| Parameter | Min | Max | Default |
|-----------|-----|-----|---------|
| Air Temperature [K] | 295.0 | 305.0 | 300.0 |
| Process Temperature [K] | 305.0 | 315.0 | 310.0 |
| Rotational Speed [rpm] | 1100 | 2860 | 1500 |
| Torque [Nm] | 10.0 | 75.0 | 40.0 |
| Tool Wear [min] | 0 | 240 | 100 |

### Model Artifacts

On first run, if `models/` is empty, the pipeline automatically:

1. Downloads the UCI AI4I 2020 dataset (if not cached in `data/`)
2. Trains XGBoost + Isolation Forest + StandardScaler
3. Evaluates on the held-out test set
4. Persists artifacts to `models/`

To **force retrain**:

```bash
# Delete cached models, then restart the app or run:
rm models/*        # Linux/macOS
Remove-Item models\*   # Windows PowerShell
python data_pipeline.py
```

---

## 🚀 Usage

### Launch the Dashboard

```bash
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

### Interactive Workflow

1. **Adjust sidebar sliders** to simulate machine sensor readings.
2. Review the **Live Operational Snapshot** KPI cards (failure risk, health index, anomaly status, RUL).
3. Navigate tabs:
   - **Model Performance** — evaluation metrics and feature importance
   - **Live Inference Engine** — status alerts, physics diagnosis, RUL gauge, SHAP plot, PDF export, working envelope
   - **Dataset Explorer** — sample of unseen test records
4. Enter an **Asset ID Tag** and click **Download Maintenance PDF** for a technician work order.

### Programmatic Inference (Python)

```python
from backend import load_trained_models, analyze_machine

iso_model, xgb_model, scaler, X_test, y_test, metrics = load_trained_models()

result = analyze_machine(
    iso_model, xgb_model, scaler,
    air_temp=300.0,
    proc_temp=310.0,
    rot_speed=1500,
    torque=40.0,
    tool_wear=100,
)

print(f"Failure Risk: {result['fail_prob']:.2%}")
print(f"Health Index: {result['health_index']:.1f}")
print(f"Diagnosis:    {result['primary_diag']}")
print(f"Anomaly:      {result['is_anomaly']}")
print(f"RUL:          {result['rul_info']['rul_minutes']} min")
```

---

## 🔬 How It Works

### 1. Data Pipeline (`data_pipeline.py`)

- Loads the **UCI AI4I 2020** dataset (10,000 industrial records)
- Applies an **80/20 stratified split** (`random_state=42`)
- Fits `StandardScaler` on training data only
- Trains **Isolation Forest** (unsupervised) and **XGBoost** (supervised, `scale_pos_weight` for imbalance)
- Saves models + metrics to `models/`

### 2. Physics Failure Engine

Rule-based diagnosis with hard safety overrides:

| Code | Failure Mode | Trigger Condition |
|------|-------------|-------------------|
| **TWF** | Tool Wear Failure | Tool wear ≥ 200 min |
| **HDF** | Heat Dissipation Failure | Temp delta < 8.6 K & RPM < 1380 |
| **PWF** | Power Failure | Power < 3500 W or > 9000 W |
| **OSF** | Overstrain Failure | Tool wear × torque > 11000 |
| **RNF** | Random Failure | Elevated ML risk without physics match |

### 3. RUL Estimation

Stress-adjusted remaining useful life based on tool wear limit (240 min), torque load, and rotational speed.

### 4. Explainability

SHAP values computed via XGBoost native `pred_contribs` (compatible with XGBoost 3.x) and rendered as waterfall plots.

---

## 🎨 Design Considerations

| Decision | Rationale |
|----------|-----------|
| **Separate `app.py` / `backend.py` / `ui.py`** | Clean separation of presentation, orchestration, and styling |
| **Cached model loading (`@st.cache_resource`)** | Eliminates 15–30s retrain penalty on every Streamlit rerun |
| **Scaled features persisted with models** | Training and inference scaling stay consistent |
| **Recall-oriented classifier** | Missing a failure is costlier than a false alarm in industrial settings |
| **Glassmorphism UI** | Premium visual identity suitable for demos, portfolios, and stakeholder reviews |
| **PDF work orders** | Bridges the gap between analytics dashboards and shop-floor action |

---

## 🗺 Roadmap

- [ ] Multi-class failure type prediction (TWF, HDF, PWF, OSF, RNF) with XGBoost multi-output
- [ ] Real-time MQTT / OPC-UA sensor ingestion
- [ ] Docker containerization & cloud deployment (AWS / Azure / GCP)
- [ ] MLflow or DVC experiment tracking
- [ ] REST API layer (FastAPI) for headless inference
- [ ] User authentication & role-based access (engineer vs. technician)
- [ ] Historical alert logging and maintenance ticket integration
- [ ] Automated CI/CD pipeline with model validation gates
- [ ] Light theme toggle and accessibility (WCAG) improvements

---

## 🛠 Troubleshooting

<details>
<summary><strong>Browser does not open automatically</strong></summary>

Ensure `.streamlit/config.toml` has `headless = false`, then restart:

```bash
streamlit run app.py
```

Or open manually: **http://localhost:8501**

</details>

<details>
<summary><strong>SHAP plot error: <code>could not convert string to float</code></strong></summary>

This project uses XGBoost `pred_contribs` instead of `shap.TreeExplainer` for XGBoost 3.x compatibility. Ensure you are on the latest `explainability.py` from this repository.

</details>

<details>
<summary><strong>PDF generation fails with font/Unicode errors</strong></summary>

The PDF generator uses ASCII-safe characters with Helvetica. Avoid Unicode bullets in custom PDF text. Ensure `fpdf2` is installed:

```bash
pip install fpdf2
```

</details>

<details>
<summary><strong>Models retrain on every page reload</strong></summary>

Verify these files exist in `models/`:

```
xgb_model.json
isolation_forest.joblib
scaler.joblib
metrics.json
```

Run `python data_pipeline.py` once to generate them.

</details>

<details>
<summary><strong>Dataset download fails (offline environment)</strong></summary>

Manually download [ai4i2020.csv](https://archive.ics.uci.edu/ml/machine-learning-databases/00601/ai4i2020.csv) and place it at:

```
data/ai4i2020.csv
```

</details>

---

## ❓ FAQ

**Q: Do I need to train models before running the app?**  
A: No. On first launch, the app detects missing artifacts in `models/` and trains automatically.

**Q: Is the dataset included in the repository?**  
A: The dataset is auto-downloaded from UCI on first run and cached locally in `data/`.

**Q: Can this connect to real factory sensors?**  
A: Not yet — the current version uses an interactive simulator. Sensor ingestion is on the [roadmap](#-roadmap).

**Q: Why is precision lower than accuracy?**  
A: Failures are rare (~3.5% of records). The model prioritizes **recall** to catch as many failures as possible.

**Q: Can I deploy this to Streamlit Cloud?**  
A: Yes. Push to GitHub, connect at [share.streamlit.io](https://share.streamlit.io), and set `app.py` as the entry point. Pre-commit trained models or allow first-run training (slower cold start).

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. **Fork** the repository
2. **Create** a feature branch: `git checkout -b feature/amazing-feature`
3. **Commit** your changes: `git commit -m "Add amazing feature"`
4. **Push** to the branch: `git push origin feature/amazing-feature`
5. **Open** a Pull Request

### Contribution Guidelines

- Keep `backend.py` logic separate from UI changes in `app.py` / `ui.py`
- Do not commit large model binaries unless necessary — document retraining steps
- Maintain zero data leakage: never evaluate on training data
- Add docstrings for new functions
- Test with `streamlit run app.py` before submitting PRs

---

## 🙏 Acknowledgements

- [UCI Machine Learning Repository](https://archive.ics.uci.edu/) — AI4I 2020 Predictive Maintenance Dataset
- [Streamlit](https://streamlit.io/) — interactive dashboard framework
- [XGBoost](https://xgboost.readthedocs.io/) — gradient boosting classifier
- [SHAP](https://shap.readthedocs.io/) — model explainability library
- [scikit-learn](https://scikit-learn.org/) — Isolation Forest & preprocessing utilities

### References

- Mathew, A. et al. *AI4I 2020 Predictive Maintenance Dataset* — UCI ML Repository
- Lundberg, S.M. & Lee, S.I. *A Unified Approach to Interpreting Model Predictions* (SHAP)

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

```
MIT License — free to use, modify, and distribute with attribution.
```

---

## 🔗 GitHub

[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/abhi5367)

---

<div align="center">

### ⭐ If this project helped you, please consider giving it a star!

*It helps others discover the repository and supports continued development.*

<br/>

**Built with precision for predictive maintenance · Open to contributions · Production-ready architecture**

<br/>

[⬆ Back to Top](#️-enterprise-predictive-maintenance-platform)

</div>
