
import streamlit as st
import pandas as pd
import plotly.express as px

from modules.data_loader import load_dataset
from modules.data_profiler import generate_data_profile
from modules.data_validator import validate_dataset
from modules.anomaly_detector import (
    detect_anomalies,
    get_anomaly_summary
)
from modules.ai_analyzer import (
    analyze_data_quality,
    generate_quality_score,
    get_quality_status
)

from config.config import (
    APP_NAME,
    APP_VERSION,
    PAGE_TITLE,
    PAGE_ICON,
    LAYOUT,
    SUPPORTED_FILE_TYPES
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------


st.markdown("""
<style>

/* Main application background */
.stApp {
    background: #0b1120;
    color: #e2e8f0;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Headings */
h1, h2, h3 {
    color: #f1f5f9 !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #1e293b, #172033) !important;
    border: 1px solid #334155 !important;
    border-radius: 14px !important;
    padding: 20px !important;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
    transition: all 0.2s ease-in-out;
}

/* Metric card hover */
[data-testid="stMetric"]:hover {
    border-color: #3b82f6 !important;
    transform: translateY(-2px);
}

/* Metric labels */
[data-testid="stMetricLabel"] {
    color: #94a3b8 !important;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #f8fafc !important;
    font-weight: 700 !important;
}

/* Metric delta */
[data-testid="stMetricDelta"] {
    color: #38bdf8 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111827 !important;
    border-right: 1px solid #263449;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #334155;
    border-radius: 10px;
    overflow: hidden;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    color: #cbd5e1;
}

/* Buttons */
.stButton > button {
    border-radius: 9px;
    font-weight: 600;
}

/* Progress bar */
.stProgress > div > div > div {
    background-color: #3b82f6;
}

/* Dividers */
hr {
    border-color: #334155 !important;
}

</style>
""", unsafe_allow_html=True)



# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "analysis" not in st.session_state:
    st.session_state.analysis = None

if "file_name" not in st.session_state:
    st.session_state.file_name = None


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🛡️ DataSentinel AI")

st.markdown(
    "### Intelligent Data Quality and Anomaly Detection Platform"
)

st.write(
    "Upload your dataset to discover data-quality issues, "
    "identify unusual records and receive actionable insights."
)

st.caption(f"Version {APP_VERSION}")

st.divider()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("🛡️ DataSentinel")

    st.markdown("### Navigation")

    st.info(
        "Upload a dataset to start your data quality analysis."
    )

    uploaded_file = st.file_uploader(
        "Upload Dataset",
        type=SUPPORTED_FILE_TYPES,
        help="Supported formats: CSV, XLSX and XLS"
    )

    st.divider()

    st.markdown("### Analysis Settings")

    contamination = st.slider(
        "Expected anomaly proportion",
        min_value=0.01,
        max_value=0.20,
        value=0.05,
        step=0.01,
        help="This is the estimated proportion of anomalies."
    )

    analyze_button = st.button(
        "🚀 Analyze Dataset",
        type="primary",
        use_container_width=True
    )

    st.divider()

    st.caption("DataSentinel AI | Built with Python and Streamlit")


# --------------------------------------------------
# DATASET ANALYSIS
# --------------------------------------------------

if analyze_button:

    if uploaded_file is None:

        st.warning("Please upload a dataset first.")

    else:

        try:

            with st.spinner("Loading and analyzing your dataset..."):

                # Load dataset
                df = load_dataset(uploaded_file)

                # Generate data profile
                profile = generate_data_profile(df)

                # Validate dataset
                validation_results = validate_dataset(df)

                # Detect anomalies
                anomaly_results = detect_anomalies(
                    df,
                    contamination=contamination
                )

                # Generate anomaly summary
                anomaly_summary = get_anomaly_summary(
                    anomaly_results
                )

                # Generate AI-style insights
                insights = analyze_data_quality(
                    profile,
                    validation_results,
                    anomaly_summary
                )

                # Calculate quality score
                quality_score = generate_quality_score(
                    profile,
                    validation_results,
                    anomaly_summary
                )

                quality_status = get_quality_status(
                    quality_score
                )

                # Store results
                st.session_state.analysis = {
                    "data": df,
                    "profile": profile,
                    "validation": validation_results,
                    "anomalies": anomaly_results,
                    "anomaly_summary": anomaly_summary,
                    "insights": insights,
                    "quality_score": quality_score,
                    "quality_status": quality_status
                }

                st.session_state.file_name = uploaded_file.name

            st.success("Dataset analysis completed successfully!")

        except Exception as error:

            st.error(f"Analysis failed: {error}")


# --------------------------------------------------
# DISPLAY DASHBOARD
# --------------------------------------------------

if st.session_state.analysis is not None:

    results = st.session_state.analysis

    df = results["data"]
    profile = results["profile"]
    overview = profile["overview"]

    st.subheader("📊 Dataset Overview")

    st.caption(f"Analyzed file: {st.session_state.file_name}")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Rows",
        f"{overview['total_rows']:,}"
    )

    col2.metric(
        "Total Columns",
        overview["total_columns"]
    )

    col3.metric(
        "Duplicate Rows",
        overview["duplicate_rows"]
    )

    col4.metric(
        "Memory Usage",
        f"{overview['memory_usage_mb']} MB"
    )

    st.divider()

    # ----------------------------------------------
    # QUALITY SCORE
    # ----------------------------------------------

    st.subheader("🎯 Data Quality Score")

    score_col1, score_col2 = st.columns([1, 2])

    with score_col1:

        st.metric(
            "Quality Score",
            f"{results['quality_score']}/100"
        )

        st.write(
            f"**Status:** {results['quality_status']}"
        )

    with score_col2:

        st.progress(
            results["quality_score"] / 100
        )

        st.caption(
            "This is a heuristic score based on detected "
            "data-quality issues."
        )

    st.divider()

    # ----------------------------------------------
    # TABS
    # ----------------------------------------------

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "Dataset Preview",
        "Data Profiling",
        "Validation",
        "Anomaly Detection",
        "AI Insights",
        "Download Reports"
    ])

    # ----------------------------------------------
    # TAB 1: DATA PREVIEW
    # ----------------------------------------------

    with tab1:

        st.subheader("Dataset Preview")

        st.dataframe(
            df.head(100),
            use_container_width=True
        )

        st.write("### Column Data Types")

        dtype_df = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values
        })

        st.dataframe(
            dtype_df,
            use_container_width=True,
            hide_index=True
        )

    # ----------------------------------------------
    # TAB 2: DATA PROFILING
    # ----------------------------------------------

    with tab2:

        st.subheader("Data Profiling")

        st.write("### Missing Values")

        missing_df = profile["missing_values"]

        st.dataframe(
            missing_df,
            use_container_width=True,
            hide_index=True
        )

        if (missing_df["Missing Values"] > 0).any():

            fig = px.bar(
                missing_df[
                    missing_df["Missing Values"] > 0
                ],
                x="Column",
                y="Missing Values",
                title="Missing Values by Column",
                color="Missing Values"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.success("No missing values detected.")

        st.write("### Numerical Summary")

        numerical_summary = profile["numerical_summary"]

        if not numerical_summary.empty:

            st.dataframe(
                numerical_summary,
                use_container_width=True
            )

        else:

            st.info("No numerical columns found.")

        st.write("### Categorical Summary")

        categorical_summary = profile["categorical_summary"]

        if not categorical_summary.empty:

            st.dataframe(
                categorical_summary,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No categorical columns found.")

        st.write("### Detailed Column Profiles")

        st.dataframe(
            profile["column_profiles"],
            use_container_width=True,
            hide_index=True
        )

    # ----------------------------------------------
    # TAB 3: DATA VALIDATION
    # ----------------------------------------------

    with tab3:

        st.subheader("Data Validation Results")

        validation = results["validation"]

        if validation.empty:

            st.success("No validation issues detected.")

        else:

            st.dataframe(
                validation,
                use_container_width=True,
                hide_index=True
            )

            severity_counts = (
                validation["Severity"]
                .value_counts()
                .reset_index()
            )

            severity_counts.columns = [
                "Severity",
                "Count"
            ]

            fig = px.pie(
                severity_counts,
                names="Severity",
                values="Count",
                title="Issues by Severity",
                hole=0.4
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    # ----------------------------------------------
    # TAB 4: ANOMALY DETECTION
    # ----------------------------------------------

    with tab4:

        st.subheader("Machine Learning Anomaly Detection")

        anomaly_summary = results["anomaly_summary"]

        a, b, c = st.columns(3)

        a.metric(
            "Total Records",
            anomaly_summary["total_records"]
        )

        b.metric(
            "Anomalies",
            anomaly_summary["anomalies"]
        )

        c.metric(
            "Anomaly Percentage",
            f"{anomaly_summary['anomaly_percentage']}%"
        )

        st.write("### Detection Results")

        anomaly_data = results["anomalies"]

        st.dataframe(
            anomaly_data[
                anomaly_data["Anomaly Status"] == "Anomaly"
            ],
            use_container_width=True
        )

        st.write("### Normal vs Anomalous Records")

        fig = px.pie(
            anomaly_data,
            names="Anomaly Status",
            title="Anomaly Distribution",
            hole=0.4
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption(
            "Anomaly scores are model scores, not probabilities. "
            "Review flagged records before taking action."
        )

    # ----------------------------------------------
    # TAB 5: AI INSIGHTS
    # ----------------------------------------------

    with tab5:

        st.subheader("🤖 Data Quality Intelligence")

        st.write(
            "Findings and recommendations generated "
            "from the dataset analysis."
        )

        insights = results["insights"]

        for _, row in insights.iterrows():

            with st.expander(
                f"{row['Category']} | {row['Priority']}"
            ):

                st.write("**Finding:**")
                st.write(row["Finding"])

                st.write("**Recommendation:**")
                st.write(row["Recommendation"])

        st.info(
            "Current insights use a rule-based analysis engine. "
            "They are not generated by a connected LLM."
        )

    # ----------------------------------------------
    # TAB 6: DOWNLOAD REPORTS
    # ----------------------------------------------

    with tab6:

        st.subheader("Download Analysis Reports")

        st.write("Export your analysis results.")

        # Download anomaly results
        anomaly_csv = results["anomalies"].to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download Anomaly Report",
            data=anomaly_csv,
            file_name="anomaly_report.csv",
            mime="text/csv"
        )

        # Download validation results
        validation_csv = results["validation"].to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download Validation Report",
            data=validation_csv,
            file_name="validation_report.csv",
            mime="text/csv"
        )

        # Download insights
        insights_csv = results["insights"].to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download AI Insights",
            data=insights_csv,
            file_name="data_quality_insights.csv",
            mime="text/csv"
        )

else:

    # ----------------------------------------------
    # INITIAL SCREEN
    # ----------------------------------------------

    st.info(
        "Upload a CSV or Excel dataset using the sidebar "
        "and click Analyze Dataset to begin."
    )

    st.markdown("### What DataSentinel AI can do")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("#### 📊 Data Profiling")
        st.write(
            "Understand dataset structure, missing values "
            "and statistical summaries."
        )

    with c2:
        st.markdown("#### 🔍 Anomaly Detection")
        st.write(
            "Identify unusual records using machine learning."
        )

    with c3:
        st.markdown("#### 🤖 AI Insights")
        st.write(
            "Understand detected issues through explanations "
            "and recommendations."
        )

    st.divider()

    st.markdown(
        "### Get started by uploading your first dataset."
    )
