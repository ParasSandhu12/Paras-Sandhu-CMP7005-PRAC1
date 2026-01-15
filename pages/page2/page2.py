import streamlit as st
import pandas as pd
from pathlib import Path

# Current page folder
PAGE_DIR = Path(__file__).parent

# Image filenames
TASK2A_IMG = PAGE_DIR / "task2a1.png"
TASK2C_IMAGES = [PAGE_DIR / f"task2c{i}.png" for i in range(1, 17)]

# -----------------------------
# Your recorded outputs (Task 2)
# -----------------------------

TASK2A_SHAPE = (29531, 17)
TASK2A_COLUMNS = [
    "City", "Date", "PM2.5", "PM10", "NO", "NO2", "NOx", "NH3", "CO", "SO2", "O3",
    "Benzene", "Toluene", "Xylene", "AQI", "AQI_Bucket", "source_file"
]
TASK2A_DTYPES = {
    "City": "object",
    "Date": "datetime64[ns]",
    "PM2.5": "float64",
    "PM10": "float64",
    "NO": "float64",
    "NO2": "float64",
    "NOx": "float64",
    "NH3": "float64",
    "CO": "float64",
    "SO2": "float64",
    "O3": "float64",
    "Benzene": "float64",
    "Toluene": "float64",
    "Xylene": "float64",
    "AQI": "float64",
    "AQI_Bucket": "object",
    "source_file": "object",
}
TASK2A_FIRST5 = [
    {
        "City": "Ahmedabad", "Date": "2015-01-01", "PM2.5": None, "PM10": None, "NO": 0.92, "NO2": 18.22, "NOx": 17.15,
        "NH3": None, "CO": 0.92, "SO2": 27.64, "O3": 133.36, "Benzene": 0.00, "Toluene": 0.02, "Xylene": 0.00,
        "AQI": None, "AQI_Bucket": None, "source_file": "Ahmedabad_data.csv"
    },
    {
        "City": "Ahmedabad", "Date": "2015-01-02", "PM2.5": None, "PM10": None, "NO": 0.97, "NO2": 15.69, "NOx": 16.46,
        "NH3": None, "CO": 0.97, "SO2": 24.55, "O3": 34.06, "Benzene": 3.68, "Toluene": 5.50, "Xylene": 3.77,
        "AQI": None, "AQI_Bucket": None, "source_file": "Ahmedabad_data.csv"
    },
    {
        "City": "Ahmedabad", "Date": "2015-01-03", "PM2.5": None, "PM10": None, "NO": 17.40, "NO2": 19.30, "NOx": 29.70,
        "NH3": None, "CO": 17.40, "SO2": 29.07, "O3": 30.70, "Benzene": 6.80, "Toluene": 16.40, "Xylene": 2.25,
        "AQI": None, "AQI_Bucket": None, "source_file": "Ahmedabad_data.csv"
    },
    {
        "City": "Ahmedabad", "Date": "2015-01-04", "PM2.5": None, "PM10": None, "NO": 1.70, "NO2": 18.48, "NOx": 17.97,
        "NH3": None, "CO": 1.70, "SO2": 18.59, "O3": 36.08, "Benzene": 4.43, "Toluene": 10.14, "Xylene": 1.00,
        "AQI": None, "AQI_Bucket": None, "source_file": "Ahmedabad_data.csv"
    },
    {
        "City": "Ahmedabad", "Date": "2015-01-05", "PM2.5": None, "PM10": None, "NO": 22.10, "NO2": 21.42, "NOx": 37.76,
        "NH3": None, "CO": 22.10, "SO2": 39.33, "O3": 39.31, "Benzene": 7.01, "Toluene": 18.89, "Xylene": 2.78,
        "AQI": None, "AQI_Bucket": None, "source_file": "Ahmedabad_data.csv"
    },
]
TASK2A_DATERANGE = ("2015-01-01", "2020-07-01")
TASK2A_NUM_CITIES = 26
TASK2A_DUPLICATES = 0

TASK2A_MISSING = [
    ("Xylene", 18109, 61.32),
    ("PM10", 11140, 37.72),
    ("NH3", 10328, 34.97),
    ("Toluene", 8041, 27.23),
    ("Benzene", 5623, 19.04),
    ("AQI_Bucket", 4681, 15.85),
    ("AQI", 4681, 15.85),
    ("PM2.5", 4598, 15.57),
    ("NOx", 4185, 14.17),
    ("O3", 4022, 13.62),
    ("SO2", 3854, 13.05),
    ("NO2", 3585, 12.14),
    ("NO", 3582, 12.13),
    ("CO", 2059, 6.97),
    ("City", 0, 0.00),
    ("Date", 0, 0.00),
    ("source_file", 0, 0.00),
]

TASK2B_SHAPE = (29531, 22)
TASK2B_DUPLICATES = 0
TASK2B_MISSING_AFTER = [
    ("AQI", 4681, 15.85),
    ("AQI_Bucket", 4681, 15.85),
    ("PM2.5", 0, 0.00),
    ("PM10", 0, 0.00),
    ("City", 0, 0.00),
    ("Date", 0, 0.00),
    ("NO2", 0, 0.00),
    ("NO", 0, 0.00),
    ("NOx", 0, 0.00),
    ("NH3", 0, 0.00),
    ("O3", 0, 0.00),
    ("Benzene", 0, 0.00),
    ("CO", 0, 0.00),
    ("SO2", 0, 0.00),
    ("Xylene", 0, 0.00),
    ("Toluene", 0, 0.00),
    ("source_file", 0, 0.00),
    ("Year", 0, 0.00),
    ("Month", 0, 0.00),
    ("Day", 0, 0.00),
    ("DayOfWeek", 0, 0.00),
    ("Season", 0, 0.00),
]

TASK2C_DESCRIPTIVE = [
    ("PM2.5", 29531.0, 64.495018, 60.418818, 0.04, 28.080, 48.170, 76.345, 949.99),
    ("PM10", 29531.0, 111.529814, 75.030435, 0.01, 63.775, 100.685, 125.615, 1000.00),
    ("NO", 29531.0, 17.586426, 21.513692, 0.02, 6.100, 10.580, 22.220, 390.68),
    ("NO2", 29531.0, 28.038496, 23.404976, 0.01, 12.080, 21.460, 36.650, 362.21),
    ("NOx", 29531.0, 31.738348, 29.538093, 0.00, 14.495, 24.290, 39.510, 467.63),
    ("NH3", 29531.0, 21.785599, 21.530224, 0.01, 10.770, 14.500, 27.070, 352.89),
    ("CO", 29531.0, 2.469716, 7.014473, 0.00, 0.510, 0.900, 1.500, 175.81),
    ("SO2", 29531.0, 15.120249, 17.676906, 0.01, 6.050, 9.900, 15.600, 193.86),
    ("O3", 29531.0, 33.794051, 20.445550, 0.01, 19.960, 29.620, 43.025, 257.73),
    ("Benzene", 29531.0, 2.879523, 14.257731, 0.00, 0.180, 1.020, 2.750, 455.03),
    ("Toluene", 29531.0, 7.250242, 17.424784, 0.00, 0.680, 2.650, 6.720, 454.85),
    ("Xylene", 29531.0, 1.968859, 4.077188, 0.00, 0.780, 1.130, 1.600, 170.37),
    ("AQI", 24850.0, 166.463581, 140.696585, 13.00, 81.000, 118.000, 208.000, 2049.00),
]

TASK2C_CITY_AQI_TOP10 = [
    ("Ahmedabad", 1334, 452.122939, 384.5, 48.0, 2049.0),
    ("Delhi", 1999, 259.487744, 257.0, 29.0, 716.0),
    ("Patna", 1459, 240.782042, 215.0, 53.0, 619.0),
    ("Gurugram", 1453, 225.123882, 208.0, 38.0, 891.0),
    ("Lucknow", 1893, 217.973059, 198.0, 39.0, 707.0),
    ("Talcher", 698, 172.886819, 128.5, 13.0, 570.0),
    ("Jorapokhar", 771, 159.251621, 133.0, 27.0, 604.0),
    ("Brajrajnagar", 713, 150.280505, 122.0, 22.0, 355.0),
    ("Kolkata", 754, 140.566313, 94.0, 26.0, 475.0),
    ("Guwahati", 495, 140.111111, 98.0, 25.0, 956.0),
]

TASK2C_TOP_POSITIVE = [
    ("CO", 0.677359),
    ("PM2.5", 0.656749),
    ("NO2", 0.534919),
    ("PM10", 0.495514),
    ("SO2", 0.485978),
    ("NOx", 0.468272),
    ("NO", 0.451285),
    ("Toluene", 0.283527),
]

TASK2C_TOP_NEGATIVE = [
    ("SO2", 0.485978),
    ("NOx", 0.468272),
    ("NO", 0.451285),
    ("Toluene", 0.283527),
    ("O3", 0.197677),
    ("Xylene", 0.181872),
    ("NH3", 0.090037),
    ("Benzene", 0.048896),
]

TASK2C_MONTHLY_HEAD = [
    (2015, 1, 343.000000),
    (2015, 2, 418.830189),
    (2015, 3, 298.160920),
    (2015, 4, 192.224852),
    (2015, 5, 193.178378),
    (2015, 6, 171.850000),
    (2015, 7, 149.625000),
    (2015, 8, 156.327957),
    (2015, 9, 165.067797),
    (2015, 10, 243.549020),
    (2015, 11, 257.886486),
    (2015, 12, 251.338798),
]

TASK2C_CITY_SEASON_HEAD = [
    ("Ahmedabad", "Monsoon", 351.595289),
    ("Ahmedabad", "Post-Monsoon", 597.550661),
    ("Ahmedabad", "Summer", 402.402299),
    ("Ahmedabad", "Winter", 559.099315),
    ("Aizawl", "Monsoon", 20.833333),
    ("Aizawl", "Summer", 39.925926),
    ("Amaravati", "Monsoon", 65.261261),
    ("Amaravati", "Post-Monsoon", 103.410000),
    ("Amaravati", "Summer", 71.575397),
    ("Amaravati", "Winter", 139.629213),
    ("Amritsar", "Monsoon", 97.961644),
    ("Amritsar", "Post-Monsoon", 189.668712),
    ("Amritsar", "Summer", 99.542773),
    ("Amritsar", "Winter", 133.644788),
    ("Bengaluru", "Monsoon", 81.025600),
    ("Bengaluru", "Post-Monsoon", 95.996721),
    ("Bengaluru", "Summer", 97.613636),
    ("Bengaluru", "Winter", 107.716814),
    ("Bhopal", "Monsoon", 72.250000),
    ("Bhopal", "Post-Monsoon", 169.885246),
]


def _show_image(path: Path, caption: str | None = None):
    if path.exists():
        st.image(str(path), caption=caption, use_container_width=True)
    else:
        st.warning(f"Image not found: {path.name}")


def run_page():
    st.title("Page 2 - Task 2: Exploratory Data Analysis (EDA)")

    st.markdown(
        """
        This page documents **Task 2 (EDA)**, covering:
        - **2a Fundamental Data Understanding**
        - **2b Data Pre-processing**
        - **2c Statistical and Visual Analysis**
        """
    )

    st.subheader("Methods Used (Task 2)")
    st.markdown(
        """
        **Task 2a: Fundamental Understanding**
        - Checked dataset shape, columns and data types
        - Reviewed the first rows of the dataset
        - Calculated missing values (count and percentage)
        - Confirmed date range and number of cities
        - Checked duplicates

        **Task 2b: Pre-processing**
        - Removed duplicates and validated no duplicates remained
        - Converted negative/invalid readings into missing values (if present)
        - Parsed and standardised Date
        - Engineered time features (Year, Month, Day, DayOfWeek) and Season
        - Imputed missing pollutant values (city-median then global median)

        **Task 2c: Analysis**
        - Produced descriptive statistics for pollutants and AQI
        - Compared AQI across cities
        - Computed correlation with AQI to identify key drivers
        - Generated monthly and city-season summaries
        - Visualised patterns using charts (provided as saved images)
        """
    )

    st.markdown("---")

    # ==========================================================
    # Task 2a
    # ==========================================================
    st.header("Task 2a - Fundamental Data Understanding")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Rows", f"{TASK2A_SHAPE[0]:,}")
    c2.metric("Columns", f"{TASK2A_SHAPE[1]:,}")
    c3.metric("Cities", f"{TASK2A_NUM_CITIES:,}")
    c4.metric("Duplicates", f"{TASK2A_DUPLICATES:,}")

    st.write("Date range:", f"{TASK2A_DATERANGE[0]} to {TASK2A_DATERANGE[1]}")

    with st.expander("Columns"):
        st.code(", ".join(TASK2A_COLUMNS), language="text")

    with st.expander("Data types"):
        dtypes_df = pd.DataFrame({"Column": list(TASK2A_DTYPES.keys()), "Dtype": list(TASK2A_DTYPES.values())})
        st.dataframe(dtypes_df, use_container_width=True)

    st.subheader("First 5 rows (preview)")
    st.dataframe(pd.DataFrame(TASK2A_FIRST5), use_container_width=True)

    st.subheader("Missing values per column (count and %)")
    missing_df = pd.DataFrame(TASK2A_MISSING, columns=["Column", "Missing_Count", "Missing_%"]).sort_values("Missing_%", ascending=False)
    st.dataframe(missing_df, use_container_width=True)

    st.markdown(
        """
        **Brief interpretation (2a):**  
        Missing values are substantial in several pollutant variables, especially **Xylene**, **PM10**, and **NH3**.
        This confirms that **missing-value handling** is necessary before meaningful statistical analysis or modelling.
        """
    )

    st.subheader("Task 2a visual output")
    st.caption("Saved output image provided from notebook execution.")
    _show_image(TASK2A_IMG, caption="Task 2a output")

    st.markdown("---")

    # ==========================================================
    # Task 2b
    # ==========================================================
    st.header("Task 2b - Data Pre-processing")

    c1, c2, c3 = st.columns(3)
    c1.metric("Shape after preprocessing", f"{TASK2B_SHAPE[0]:,} x {TASK2B_SHAPE[1]:,}")
    c2.metric("Duplicates after preprocessing", f"{TASK2B_DUPLICATES:,}")
    c3.metric("Pollutant missing after imputation", "0% (pollutants)")

    st.subheader("Missing values after pollutant imputation")
    missing_after_df = pd.DataFrame(TASK2B_MISSING_AFTER, columns=["Column", "Missing_Count", "Missing_%"]).sort_values("Missing_%", ascending=False)
    st.dataframe(missing_after_df, use_container_width=True)

    st.markdown(
        """
        **Brief interpretation (2b):**  
        After preprocessing, missing values for pollutant variables were reduced to **0%** due to imputation.
        Only **AQI** and **AQI_Bucket** remain missing (~15.85%), which is expected because these values are not always reported.
        """
    )

    st.markdown("---")

    # ==========================================================
    # Task 2c
    # ==========================================================
    st.header("Task 2c - Statistical and Visual Analysis")

    st.subheader("Descriptive statistics (numeric)")
    desc_df = pd.DataFrame(
        TASK2C_DESCRIPTIVE,
        columns=["Feature", "count", "mean", "std", "min", "25%", "50%", "75%", "max"]
    )
    st.dataframe(desc_df, use_container_width=True)

    st.subheader("City-level AQI summary (Top 10 by mean AQI)")
    city_aqi_df = pd.DataFrame(
        TASK2C_CITY_AQI_TOP10,
        columns=["City", "count", "mean", "median", "min", "max"]
    )
    st.dataframe(city_aqi_df, use_container_width=True)

    st.markdown(
        """
        **Brief interpretation (2c - cities):**  
        AQI varies significantly by location. **Ahmedabad** shows the highest mean AQI among the listed cities,
        indicating frequent high pollution episodes compared to other monitored cities.
        """
    )

    st.subheader("Correlations with AQI")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("Top positive correlations (strongest drivers)")
        pos_df = pd.DataFrame(TASK2C_TOP_POSITIVE, columns=["Feature", "Correlation_with_AQI"])
        st.dataframe(pos_df, use_container_width=True)

    with col2:
        st.markdown("Lowest correlations (weaker relationships in this output)")
        neg_df = pd.DataFrame(TASK2C_TOP_NEGATIVE, columns=["Feature", "Correlation_with_AQI"])
        st.dataframe(neg_df, use_container_width=True)

    st.markdown(
        """
        **Brief interpretation (2c - correlations):**  
        The strongest positive correlations with AQI are **CO**, **PM2.5**, and **NO2**, suggesting these pollutants are
        key explanatory variables for AQI variation in this dataset.
        """
    )

    st.subheader("Monthly average AQI (sample rows)")
    monthly_df = pd.DataFrame(TASK2C_MONTHLY_HEAD, columns=["Year", "Month", "AQI"])
    st.dataframe(monthly_df, use_container_width=True)

    st.subheader("City-season average AQI (sample rows)")
    city_season_df = pd.DataFrame(TASK2C_CITY_SEASON_HEAD, columns=["City", "Season", "AQI"])
    st.dataframe(city_season_df, use_container_width=True)

    st.markdown(
        """
        **Brief interpretation (2c - time/season):**  
        Monthly and seasonal summaries show that AQI changes over time and may exhibit seasonal patterns
        (e.g., higher pollution during winter or post-monsoon periods in some cities).
        """
    )

    st.subheader("Task 2c visual outputs (saved images)")
    st.caption("Images generated from EDA plots (task2c1.png to task2c16.png) stored in this folder.")

    # Display images in a tidy grid
    grid_cols = 2
    rows = [TASK2C_IMAGES[i:i + grid_cols] for i in range(0, len(TASK2C_IMAGES), grid_cols)]

    for row_imgs in rows:
        cols = st.columns(grid_cols)
        for j, img_path in enumerate(row_imgs):
            with cols[j]:
                _show_image(img_path, caption=img_path.name)

    st.markdown("---")
    st.markdown(
        """
        **Output saved for next task:**  
        The cleaned dataset produced at the end of Task 2 was saved as `india_air_quality_cleaned_task2.csv`,
        which is used in **Task 3 (Model Building)** and deployed in the Streamlit prediction page.
        """
    )
