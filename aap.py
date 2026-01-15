import streamlit as st
from pathlib import Path

# -----------------------------
# App configuration
# -----------------------------
st.set_page_config(
    page_title="CMP7005 PRAC1 | Air Quality Application",
    layout="wide"
)

# -----------------------------
DATA_PATH = Path("data") / "india_air_quality_cleaned_task2.csv"
MODEL_PATH = Path("model") / "best_aqi_model.pkl"

# -----------------------------
# Helpers
# -----------------------------
def file_status(path: Path) -> str:
    """Returns a short status string for a file path."""
    try:
        if path.exists():
            size_kb = path.stat().st_size / 1024
            return f"Found ({size_kb:,.1f} KB)"
        return "Not found"
    except Exception as e:
        return f"Error: {e}"

def safe_import_page(module_path: str):
    """
    Imports a page module and returns its run_page function.
    The page module must define: run_page()
    """
    try:
        module = __import__(module_path, fromlist=["run_page"])
        if not hasattr(module, "run_page"):
            st.error(f"Page module '{module_path}' does not define run_page().")
            st.stop()
        return module.run_page
    except ModuleNotFoundError:
        st.error(f"Could not find page module: {module_path}")
        st.info("Check your folder structure and file names match the imports.")
        st.stop()
    except Exception as e:
        st.error(f"Error importing page '{module_path}': {e}")
        st.stop()

# -----------------------------
# Header (Home page intro)
# -----------------------------
st.title("Air Quality Analysis and Forecasting Application")
st.caption("CMP7005 Programming for Data Analysis — PRAC1")

st.write(
    "This Streamlit application provides three sections: Data Overview, EDA, "
    "and Modelling & Prediction. Use the sidebar to navigate."
)

# -----------------------------
# Sidebar navigation (manual multipage)
# -----------------------------
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a section",
    [
        "Home",
        "Page 1 - Data Overview",
        "Page 2 - Exploratory Data Analysis",
        "Page 3 - Modelling and Prediction",
    ],
)

st.sidebar.markdown("---")
st.sidebar.subheader("Required files")
st.sidebar.write(f"Dataset: {DATA_PATH}  ->  {file_status(DATA_PATH)}")
st.sidebar.write(f"Model:   {MODEL_PATH}  ->  {file_status(MODEL_PATH)}")

# -----------------------------
# Route pages
# -----------------------------
if page == "Home":
    st.subheader("Overview")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(
            """
            **Purpose**
            - Present dataset outputs and insights in a GUI format.
            - Demonstrate EDA methods (univariate, bivariate, multivariate).
            - Provide AQI prediction using a trained ML model.
            """
        )
    with col2:
        st.markdown(
            """
            **How to use**
            1. Open "Page 1 - Data Overview" to view dataset structure and missing values.
            2. Open "Page 2 - Exploratory Data Analysis" to view plots and insights.
            3. Open "Page 3 - Modelling and Prediction" to predict AQI using pollutant inputs.
            """
        )

    st.subheader("Notes for assessment")
    st.write(
        "Each page includes brief explanations of the methods used and displays "
        "outputs (tables/plots/images). Images for each page can be placed inside "
        "the corresponding page folder and loaded from there."
    )

elif page == "Page 1 - Data Overview":
    run_page = safe_import_page("pages.page1.page1")
    run_page()

elif page == "Page 2 - Exploratory Data Analysis":
    run_page = safe_import_page("pages.page2.page2")
    run_page()

elif page == "Page 3 - Modelling and Prediction":
    run_page = safe_import_page("pages.page3.page3")
    run_page()
