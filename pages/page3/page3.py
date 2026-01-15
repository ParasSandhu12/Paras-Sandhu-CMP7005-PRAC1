import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path

# project paths
DATA_PATH = Path("data") / "india_air_quality_cleaned_task2.csv"
MODEL_PATH = Path("model") / "best_aqi_model.pkl"

FEATURE_COLS = [
    "PM2.5", "PM10", "NO", "NO2", "NOx", "NH3",
    "CO", "SO2", "O3", "Benzene", "Toluene", "Xylene"
]

# Recorded Task 3 outputs
RECORDED = {
    "dataset_shape": (29531, 22),
    "rows_used_for_modelling": 24850,
    "train_size": (19880, 12),
    "test_size": (4970, 12),
    "linear_regression": {"MAE": 31.00, "RMSE": 59.32, "R2": 0.808},
    "random_forest": {"MAE": 20.83, "RMSE": 40.88, "R2": 0.909},
    "comparison": [
        ("Linear Regression", 31.001591, 59.320534, 0.807825),
        ("Random Forest", 20.833371, 40.883227, 0.908720),
    ],
    "feature_importance": [
        ("PM2.5", 0.494359),
        ("CO", 0.368575),
        ("NO", 0.038073),
        ("PM10", 0.033140),
        ("O3", 0.013881),
        ("NOx", 0.011467),
        ("SO2", 0.010003),
        ("NO2", 0.007849),
        ("Toluene", 0.007805),
        ("Xylene", 0.006298),
        ("Benzene", 0.005117),
        ("NH3", 0.003433),
    ],
}

@st.cache_resource
def load_model(path: Path):
    import joblib
    return joblib.load(path)

def aqi_bucket(aqi: float) -> str:
    if aqi <= 50: return "Good"
    elif aqi <= 100: return "Satisfactory"
    elif aqi <= 200: return "Moderate"
    elif aqi <= 300: return "Poor"
    elif aqi <= 400: return "Very Poor"
    else: return "Severe"

def run_page():
    st.title("Page 3 - Task 3: Model Building (AQI Prediction)")

    st.markdown(
        """
        This page documents **Task 3 (Model Building)**.
        The objective was to develop and evaluate machine learning models to predict **AQI** using pollutant features.
        Two models were compared:
        - **Linear Regression** (baseline model)
        - **Random Forest Regressor** (non-linear ensemble model)
        """
    )

    st.subheader("Methods Used (Task 3)")
    st.markdown(
        """
        - Selected pollutant variables as predictors (PM2.5, PM10, NO, NO2, NOx, NH3, CO, SO2, O3, Benzene, Toluene, Xylene)
        - Removed rows where the target (AQI) was missing for supervised training
        - Split data into training and testing sets (80/20)
        - Trained and evaluated:
          - Linear Regression as a baseline
          - Random Forest to capture non-linear relationships
        - Evaluated performance using:
          - MAE (Mean Absolute Error)
          - RMSE (Root Mean Squared Error)
          - R² (Coefficient of Determination)
        - Extracted feature importance from Random Forest for interpretability
        - Saved best model for deployment in the application
        """
    )

    st.markdown("---")

    st.subheader("Data used for modelling (recorded)")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Dataset shape", f"{RECORDED['dataset_shape'][0]:,} x {RECORDED['dataset_shape'][1]:,}")
    c2.metric("Rows used (AQI available)", f"{RECORDED['rows_used_for_modelling']:,}")
    c3.metric("Train size", f"{RECORDED['train_size'][0]:,} x {RECORDED['train_size'][1]:,}")
    c4.metric("Test size", f"{RECORDED['test_size'][0]:,} x {RECORDED['test_size'][1]:,}")

    st.subheader("Model performance (recorded)")
    perf_df = pd.DataFrame(
        RECORDED["comparison"],
        columns=["Model", "MAE", "RMSE", "R2_Score"]
    )
    st.dataframe(perf_df, use_container_width=True)

    st.markdown(
        """
        **Interpretation:**  
        The Random Forest model outperformed Linear Regression on all metrics, achieving a higher **R²** and lower errors.
        This suggests AQI depends on pollutants in a **non-linear** way, which Random Forest captures effectively.
        """
    )

    st.subheader("Feature importance (Random Forest)")
    imp_df = pd.DataFrame(RECORDED["feature_importance"], columns=["Feature", "Importance"])
    st.dataframe(imp_df, use_container_width=True)

    st.markdown(
        """
        **Interpretation:**  
        The most influential predictors were **PM2.5** and **CO**, indicating these pollutants contribute strongly
        to AQI predictions in the trained model.
        """
    )

    st.markdown("---")

    st.subheader("Deployment check (optional)")
    st.caption(
        "If `model/best_aqi_model.pkl` exists in this project, the page will load it and allow interactive prediction."
    )

    if not MODEL_PATH.exists():
        st.warning("Model file not found in project folder.")
        st.info("Place your saved model at: model/best_aqi_model.pkl")
        st.stop()

    try:
        model = load_model(MODEL_PATH)
        st.success("Model loaded successfully from model/best_aqi_model.pkl")
    except Exception as e:
        st.error(f"Could not load model: {e}")
        st.stop()

    st.subheader("Interactive AQI prediction")
    st.write("Enter pollutant values below and click Predict.")

    inputs = {}
    col1, col2, col3 = st.columns(3)
    for i, feat in enumerate(FEATURE_COLS):
        if i % 3 == 0:
            inputs[feat] = col1.number_input(feat, value=0.0, step=0.1)
        elif i % 3 == 1:
            inputs[feat] = col2.number_input(feat, value=0.0, step=0.1)
        else:
            inputs[feat] = col3.number_input(feat, value=0.0, step=0.1)

    input_df = pd.DataFrame([inputs])

    if st.button("Predict AQI"):
        try:
            pred = float(model.predict(input_df)[0])
            st.success(f"Predicted AQI: {pred:.2f}")
            st.info(f"Estimated AQI Category: {aqi_bucket(pred)}")
        except Exception as e:
            st.error(f"Prediction failed: {e}")

    st.markdown("---")
    st.markdown(
        """
        **Next step:**  
        The saved model is now deployed inside the Streamlit application for interactive prediction, which supports the
        application development requirement of the assessment.
        """
    )
