
import pandas as pd
import numpy as np

from sklearn.ensemble import IsolationForest
from sklearn.impute import SimpleImputer


def detect_anomalies(
    df,
    contamination=0.05,
    random_state=42
):
    """
    Detect anomalies in numerical columns using Isolation Forest.

    Returns:
        DataFrame containing original records and anomaly results.
    """

    if df is None or df.empty:
        raise ValueError("Dataset is empty or invalid.")

    # Select numerical columns
    numerical_df = df.select_dtypes(include=np.number)

    if numerical_df.empty:
        raise ValueError(
            "Anomaly detection requires numerical columns."
        )

    # Remove columns containing only missing values
    numerical_df = numerical_df.dropna(axis=1, how="all")

    if numerical_df.empty:
        raise ValueError(
            "No numerical columns contain usable values."
        )

    # Replace infinite values with missing values
    numerical_df = numerical_df.replace(
        [np.inf, -np.inf],
        np.nan
    )

    # Fill missing numerical values using median
    imputer = SimpleImputer(strategy="median")
    processed_data = imputer.fit_transform(numerical_df)

    # Train Isolation Forest
    model = IsolationForest(
        contamination=contamination,
        random_state=random_state,
        n_estimators=100
    )

    predictions = model.fit_predict(processed_data)

    # -1 means anomaly, 1 means normal
    results = df.copy()

    results["Anomaly Status"] = np.where(
        predictions == -1,
        "Anomaly",
        "Normal"
    )

    # Anomaly score: lower values indicate more unusual observations
    results["Anomaly Score"] = model.decision_function(
        processed_data
    )

    return results


def get_anomaly_summary(results):
    """Generate a summary of detected anomalies."""

    if "Anomaly Status" not in results.columns:
        raise ValueError(
            "Run anomaly detection before generating the summary."
        )

    total_records = len(results)

    anomaly_count = int(
        (results["Anomaly Status"] == "Anomaly").sum()
    )

    normal_count = int(
        (results["Anomaly Status"] == "Normal").sum()
    )

    anomaly_percentage = (
        anomaly_count / total_records * 100
        if total_records > 0 else 0
    )

    return {
        "total_records": total_records,
        "anomalies": anomaly_count,
        "normal_records": normal_count,
        "anomaly_percentage": round(anomaly_percentage, 2)
    }
