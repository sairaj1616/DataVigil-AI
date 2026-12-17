
import pandas as pd
import numpy as np


def get_dataset_overview(df):
    """Return general information about the dataset."""

    return {
        "total_rows": int(df.shape[0]),
        "total_columns": int(df.shape[1]),
        "total_cells": int(df.size),
        "duplicate_rows": int(df.duplicated().sum()),
        "memory_usage_mb": round(
            df.memory_usage(deep=True).sum() / (1024 ** 2), 2
        )
    }


def get_missing_values(df):
    """Calculate missing values and percentages for every column."""

    missing_count = df.isnull().sum()

    missing_percentage = (
        missing_count / len(df) * 100
        if len(df) > 0
        else missing_count
    )

    result = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": missing_count.values,
        "Missing Percentage": missing_percentage.values
    })

    return result.sort_values(
        by="Missing Percentage",
        ascending=False
    ).reset_index(drop=True)


def get_column_profiles(df):
    """Generate a detailed profile for each column."""

    profiles = []

    for column in df.columns:
        series = df[column]

        profile = {
            "Column": str(column),
            "Data Type": str(series.dtype),
            "Non-Null Count": int(series.count()),
            "Missing Count": int(series.isnull().sum()),
            "Missing Percentage": round(
                series.isnull().mean() * 100, 2
            ),
            "Unique Values": int(series.nunique()),
            "Duplicate Values": int(series.duplicated().sum())
        }

        if pd.api.types.is_numeric_dtype(series):
            profile.update({
                "Mean": round(float(series.mean()), 2)
                if series.count() else None,

                "Median": round(float(series.median()), 2)
                if series.count() else None,

                "Standard Deviation": round(
                    float(series.std()), 2
                ) if series.count() > 1 else None,

                "Minimum": float(series.min())
                if series.count() else None,

                "Maximum": float(series.max())
                if series.count() else None
            })

        else:
            mode = series.mode()

            profile.update({
                "Most Frequent Value": (
                    str(mode.iloc[0]) if not mode.empty else None
                )
            })

        profiles.append(profile)

    return pd.DataFrame(profiles)


def get_numerical_summary(df):
    """Return statistical summary of numerical columns."""

    numerical_df = df.select_dtypes(include=np.number)

    if numerical_df.empty:
        return pd.DataFrame()

    return numerical_df.describe().T.round(2)


def get_categorical_summary(df):
    """Return summary of categorical columns."""

    categorical_df = df.select_dtypes(
        include=["object", "category", "bool"]
    )

    if categorical_df.empty:
        return pd.DataFrame()

    summary = []

    for column in categorical_df.columns:
        summary.append({
            "Column": column,
            "Unique Values": int(categorical_df[column].nunique()),
            "Most Frequent Value": (
                str(categorical_df[column].mode().iloc[0])
                if not categorical_df[column].mode().empty
                else None
            ),
            "Most Frequent Count": int(
                categorical_df[column].value_counts().iloc[0]
            ) if not categorical_df[column].value_counts().empty else 0
        })

    return pd.DataFrame(summary)


def generate_data_profile(df):
    """Generate the complete dataset profile."""

    if df is None or not isinstance(df, pd.DataFrame):
        raise ValueError("A valid Pandas DataFrame is required.")

    if df.empty:
        raise ValueError("Cannot profile an empty dataset.")

    return {
        "overview": get_dataset_overview(df),
        "missing_values": get_missing_values(df),
        "column_profiles": get_column_profiles(df),
        "numerical_summary": get_numerical_summary(df),
        "categorical_summary": get_categorical_summary(df)
    }
