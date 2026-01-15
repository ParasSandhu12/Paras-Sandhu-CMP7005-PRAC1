import streamlit as st
import pandas as pd
from pathlib import Path

MERGED_CSV_PATH = Path("data") / "india_air_quality_merged.csv"

TASK1_SUMMARY = {
    "Extracted ZIP to": "/content/assessment_data_extracted",
    "Found CSV files": 26,
    "Sample files": [
        "/content/assessment_data_extracted/Ahmedabad_data.csv",
        "/content/assessment_data_extracted/Aizawl_data.csv",
        "/content/assessment_data_extracted/Amaravati_data.csv",
        "/content/assessment_data_extracted/Amritsar_data.csv",
        "/content/assessment_data_extracted/Bengaluru_data.csv",
    ],
    "Merged shape": (29531, 17),
    "Columns": [
        "City", "Date", "PM2.5", "PM10", "NO", "NO2", "NOx", "NH3", "CO", "SO2", "O3",
        "Benzene", "Toluene", "Xylene", "AQI", "AQI_Bucket", "source_file"
    ],
    "Duplicate rows": 0,
    "Date range": ("2015-01-01", "2020-07-01"),
    "Unique cities": 26,
    "Top missing columns": [
        ("Xylene", 18109),
        ("PM10", 11140),
        ("NH3", 10328),
        ("Toluene", 8041),
        ("Benzene", 5623),
        ("AQI_Bucket", 4681),
        ("AQI", 4681),
        ("PM2.5", 4598),
        ("NOx", 4185),
        ("O3", 4022),
    ],
}


@st.cache_data
def load_merged_csv(path: Path) -> pd.DataFrame | None:
    """Load the merged CSV (if present). Returns None if missing/unreadable."""
    if not path.exists():
        return None
    df = pd.read_csv(path)
    # Parse Date for correct range display
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce", dayfirst=True)
    return df


def run_page():
    st.title("Page 1 - Task 1: Data Handling Summary")

    st.markdown(
        """
        This page documents **Task 1 (Data Handling)**.  
        The objective was to **extract the ZIP**, **read all city CSV files**, **merge them into one dataset**, and perform
        **basic inspection** (shape, columns, data types, missing values, duplicates).  
        """
    )

    st.subheader("Methods Used (Task 1)")
    st.markdown(
        """
        - Extracted the provided ZIP dataset into a working directory.
        - Detected all `.csv` files and read them into pandas DataFrames.
        - Standardised column names and concatenated all city files into one merged dataset (`df_all`).
        - Performed initial inspection:
          - dataset shape and columns
          - data types
          - first rows preview
          - missing values summary
          - duplicate check
        - Standardised key fields:
          - parsed `Date` into datetime format
          - converted pollutant columns to numeric
        """
    )

    st.subheader("Task 1 Output Summary (Recorded)")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("CSV files found", TASK1_SUMMARY["Found CSV files"])
    c2.metric("Merged rows", f"{TASK1_SUMMARY['Merged shape'][0]:,}")
    c3.metric("Merged columns", f"{TASK1_SUMMARY['Merged shape'][1]:,}")
    c4.metric("Duplicate rows", TASK1_SUMMARY["Duplicate rows"])

    with st.expander("Extraction & file discovery details"):
        st.write("Extracted ZIP to:", TASK1_SUMMARY["Extracted ZIP to"])
        st.write("Sample files detected:")
        for f in TASK1_SUMMARY["Sample files"]:
            st.code(f, language="text")

    st.subheader("Merged Dataset Structure")
    st.write("Merged columns:")
    st.code(", ".join(TASK1_SUMMARY["Columns"]), language="text")

    st.write("Date range (after standardisation):", f"{TASK1_SUMMARY['Date range'][0]} to {TASK1_SUMMARY['Date range'][1]}")
    st.write("Unique cities:", TASK1_SUMMARY["Unique cities"])

    st.subheader("Missing Values (Top 10 columns)")
    miss_df = pd.DataFrame(TASK1_SUMMARY["Top missing columns"], columns=["Column", "Missing_Count"])
    miss_df["Missing_%"] = (miss_df["Missing_Count"] / TASK1_SUMMARY["Merged shape"][0] * 100).round(2)
    st.dataframe(miss_df, use_container_width=True)

    st.markdown(
        """
        **Interpretation:**  
        Several pollutant variables (e.g., Xylene, PM10, NH3) contain a high proportion of missing values.
        These missing values must be handled carefully in Task 2 (EDA and preprocessing) to avoid biased analysis.
        """
    )

    st.subheader("Load the merged dataset (optional display)")
    st.caption(
        "If you copy your merged output into this project as `data/india_air_quality_merged.csv`, "
        "the app will display a live preview and data types here."
    )

    df = load_merged_csv(MERGED_CSV_PATH)

    if df is None:
        st.warning("Merged CSV not found in the project.")
        st.info("To enable preview: place the file at `data/india_air_quality_merged.csv`.")
    else:
        st.success("Merged CSV loaded successfully from project folder.")
        st.write("Shape:", df.shape)

        # Data types table
        dtypes_df = pd.DataFrame({"Column": df.columns, "Dtype": df.dtypes.astype(str)})
        st.subheader("Data Types (from merged CSV)")
        st.dataframe(dtypes_df, use_container_width=True)

        # Head preview
        st.subheader("First 10 rows (Preview)")
        st.dataframe(df.head(10), use_container_width=True)

        # Missing values (computed from file)
        st.subheader("Missing Values (computed from merged CSV)")
        missing_count = df.isna().sum().sort_values(ascending=False)
        missing_pct = (missing_count / len(df) * 100).round(2)
        missing_table = pd.DataFrame({"Missing_Count": missing_count, "Missing_%": missing_pct})
        st.dataframe(missing_table.head(15), use_container_width=True)

        # Duplicates
        st.subheader("Duplicate Check (computed)")
        st.write("Duplicate rows:", int(df.duplicated().sum()))

        # Date range (computed)
        if "Date" in df.columns:
            st.subheader("Date Range (computed)")
            st.write("Min date:", df["Date"].min())
            st.write("Max date:", df["Date"].max())

        # City count (computed)
        if "City" in df.columns:
            st.subheader("Unique Cities (computed)")
            st.write("Count:", int(df["City"].nunique()))

    st.markdown("---")
    st.markdown(
        """
        **Link to next task:**  
        Task 2 (EDA) builds on this merged dataset to perform deeper exploratory analysis,
        visualisations, and preprocessing (handling missing values, outliers, and feature engineering).
        """
    )
