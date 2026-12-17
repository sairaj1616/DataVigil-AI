
import pandas as pd


def analyze_data_quality(profile, validation_results, anomaly_summary):
    """
    Analyze dataset quality findings and generate
    explanations and recommendations.
    """

    insights = []

    overview = profile["overview"]
    missing_values = profile["missing_values"]

    total_rows = overview["total_rows"]
    total_columns = overview["total_columns"]
    duplicate_rows = overview["duplicate_rows"]

    # Dataset overview
    insights.append({
        "Category": "Dataset Overview",
        "Finding": (
            f"The dataset contains {total_rows} records "
            f"and {total_columns} columns."
        ),
        "Recommendation": "Review the dataset structure before analysis.",
        "Priority": "Info"
    })

    # Missing value analysis
    missing_columns = missing_values[
        missing_values["Missing Values"] > 0
    ]

    if not missing_columns.empty:
        for _, row in missing_columns.iterrows():
            percentage = row["Missing Percentage"]

            if percentage >= 30:
                priority = "High"
                recommendation = (
                    "Investigate why so many values are missing. "
                    "Consider appropriate imputation or column removal."
                )
            elif percentage >= 10:
                priority = "Medium"
                recommendation = (
                    "Review missing records and consider suitable "
                    "imputation techniques."
                )
            else:
                priority = "Low"
                recommendation = (
                    "Review the missing entries and consider "
                    "appropriate imputation."
                )

            insights.append({
                "Category": "Missing Values",
                "Finding": (
                    f"Column '{row['Column']}' contains "
                    f"{int(row['Missing Values'])} missing values "
                    f"({percentage:.2f}%)."
                ),
                "Recommendation": recommendation,
                "Priority": priority
            })

    else:
        insights.append({
            "Category": "Missing Values",
            "Finding": "No missing values detected.",
            "Recommendation": "No action required.",
            "Priority": "Info"
        })

    # Duplicate analysis
    if duplicate_rows > 0:
        insights.append({
            "Category": "Duplicate Records",
            "Finding": (
                f"{duplicate_rows} duplicate records were detected."
            ),
            "Recommendation": (
                "Review duplicate records and remove them "
                "if they are unintended."
            ),
            "Priority": "Medium"
        })

    # Validation analysis
    if validation_results is not None and not validation_results.empty:
        for _, row in validation_results.iterrows():
            insights.append({
                "Category": row["Issue"],
                "Finding": (
                    f"{row['Count']} issue(s) found in "
                    f"'{row['Column']}'."
                ),
                "Recommendation": (
                    f"Review the {row['Issue'].lower()} "
                    f"in the affected column."
                ),
                "Priority": row["Severity"]
            })

    # Anomaly analysis
    if anomaly_summary is not None:
        anomaly_count = anomaly_summary["anomalies"]
        anomaly_percentage = anomaly_summary["anomaly_percentage"]

        if anomaly_count > 0:
            insights.append({
                "Category": "Anomaly Detection",
                "Finding": (
                    f"{anomaly_count} unusual records detected "
                    f"({anomaly_percentage:.2f}% of the dataset)."
                ),
                "Recommendation": (
                    "Investigate unusual records to determine "
                    "whether they represent errors or valid rare events."
                ),
                "Priority": "High"
            })
        else:
            insights.append({
                "Category": "Anomaly Detection",
                "Finding": "No anomalies detected by the model.",
                "Recommendation": "Continue monitoring the dataset.",
                "Priority": "Info"
            })

    return pd.DataFrame(insights)


def generate_quality_score(
    profile,
    validation_results,
    anomaly_summary
):
    """
    Calculate an initial rule-based data quality score.

    This is a heuristic score, not a certified quality metric.
    """

    overview = profile["overview"]

    total_rows = overview["total_rows"]
    total_columns = overview["total_columns"]

    if total_rows == 0 or total_columns == 0:
        return 0

    score = 100.0

    # Penalize missing values
    missing_values = profile["missing_values"]
    total_cells = total_rows * total_columns

    missing_count = int(
        missing_values["Missing Values"].sum()
    )

    missing_percentage = (
        missing_count / total_cells * 100
    )

    score -= missing_percentage * 0.5

    # Penalize duplicate records
    duplicate_percentage = (
        overview["duplicate_rows"] / total_rows * 100
    )

    score -= duplicate_percentage * 0.3

    # Penalize validation issues
    if validation_results is not None and not validation_results.empty:
        severity_weights = {
            "High": 3,
            "Medium": 1.5,
            "Low": 0.5
        }

        penalty = sum(
            severity_weights.get(severity, 0)
            for severity in validation_results["Severity"]
        )

        score -= min(penalty, 20)

    # Anomalies are flagged for review, not automatically treated as errors
    # Therefore, they do not reduce the quality score.

    return round(max(0, min(100, score)), 2)


def get_quality_status(score):
    """Convert quality score into a readable status."""

    if score >= 90:
        return "Excellent"
    elif score >= 75:
        return "Good"
    elif score >= 50:
        return "Needs Improvement"
    else:
        return "Poor"
