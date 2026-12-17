
import pandas as pd
import numpy as np


def check_missing_values(df):
    """Identify missing values in each column."""

    missing = df.isnull().sum()

    results = []

    for column, count in missing.items():
        if count > 0:
            results.append({
                "Issue": "Missing Values",
                "Column": str(column),
                "Count": int(count),
                "Severity": "High"
            })

    return results


def check_duplicates(df):
    """Identify duplicate records."""

    duplicate_count = int(df.duplicated().sum())

    if duplicate_count > 0:
        return [{
            "Issue": "Duplicate Records",
            "Column": "Entire Dataset",
            "Count": duplicate_count,
            "Severity": "Medium"
        }]

    return []


def check_empty_columns(df):
    """Identify columns containing only missing values."""

    results = []

    for column in df.columns:
        if df[column].isnull().all():
            results.append({
                "Issue": "Empty Column",
                "Column": str(column),
                "Count": 1,
                "Severity": "High"
            })

    return results


def check_constant_columns(df):
    """Identify columns with only one distinct non-null value."""

    results = []

    for column in df.columns:
        if df[column].nunique(dropna=True) == 1:
            results.append({
                "Issue": "Constant Column",
                "Column": str(column),
                "Count": 1,
                "Severity": "Low"
            })

    return results


def check_whitespace(df):
    """Identify text values with leading or trailing spaces."""

    results = []

    for column in df.select_dtypes(include=["object", "string"]).columns:
        values = df[column].dropna()

        invalid_count = values.apply(
            lambda value: isinstance(value, str)
            and value != value.strip()
        ).sum()

        if invalid_count > 0:
            results.append({
                "Issue": "Leading/Trailing Whitespace",
                "Column": str(column),
                "Count": int(invalid_count),
                "Severity": "Low"
            })

    return results


def check_infinite_values(df):
    """Identify positive and negative infinite numerical values."""

    results = []

    numerical_df = df.select_dtypes(include=np.number)

    for column in numerical_df.columns:
        infinite_count = int(
            np.isinf(numerical_df[column]).sum()
        )

        if infinite_count > 0:
            results.append({
                "Issue": "Infinite Values",
                "Column": str(column),
                "Count": infinite_count,
                "Severity": "High"
            })

    return results


def validate_dataset(df):
    """Run all data validation checks."""

    if df is None or not isinstance(df, pd.DataFrame):
        raise ValueError("A valid Pandas DataFrame is required.")

    if df.empty:
        raise ValueError("Cannot validate an empty dataset.")

    issues = []

    checks = [
        check_missing_values,
        check_duplicates,
        check_empty_columns,
        check_constant_columns,
        check_whitespace,
        check_infinite_values
    ]

    for check in checks:
        issues.extend(check(df))

    results = pd.DataFrame(
        issues,
        columns=["Issue", "Column", "Count", "Severity"]
    )

    return results


def get_validation_summary(validation_results):
    """Generate a summary of validation issues."""

    if validation_results.empty:
        return {
            "total_issues": 0,
            "high_severity": 0,
            "medium_severity": 0,
            "low_severity": 0,
            "status": "Excellent"
        }

    high = int(
        (validation_results["Severity"] == "High").sum()
    )

    medium = int(
        (validation_results["Severity"] == "Medium").sum()
    )

    low = int(
        (validation_results["Severity"] == "Low").sum()
    )

    return {
        "total_issues": len(validation_results),
        "high_severity": high,
        "medium_severity": medium,
        "low_severity": low,
        "status": "Needs Attention" if high > 0 else "Review Recommended"
    }
