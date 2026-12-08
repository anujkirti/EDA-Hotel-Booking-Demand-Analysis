"""Reusable helper functions for the Hotel Booking Demand EDA project."""
from __future__ import annotations

import numpy as np
import pandas as pd


def missing_value_report(data: pd.DataFrame) -> pd.DataFrame:
    """Return missing-value counts and percentages for every column."""
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame")
    counts = data.isna().sum()
    percentages = (counts / max(len(data), 1) * 100).round(2)
    report = pd.DataFrame({
        "missing_count": counts,
        "missing_percent": percentages,
        "dtype": data.dtypes.astype(str),
    })
    return report.sort_values(["missing_percent", "missing_count"], ascending=False)


def iqr_outlier_report(series: pd.Series, multiplier: float = 1.5) -> dict:
    """Calculate Tukey IQR bounds and outlier counts for a numeric Series."""
    if multiplier <= 0:
        raise ValueError("multiplier must be positive")
    values = pd.to_numeric(series, errors="coerce").replace([np.inf, -np.inf], np.nan).dropna()
    if values.empty:
        return {"q1": np.nan, "q3": np.nan, "iqr": np.nan,
                "lower_bound": np.nan, "upper_bound": np.nan,
                "outlier_count": 0, "outlier_percent": 0.0, "valid_count": 0}
    q1 = float(values.quantile(0.25))
    q3 = float(values.quantile(0.75))
    iqr = q3 - q1
    lower = q1 - multiplier * iqr
    upper = q3 + multiplier * iqr
    mask = (values < lower) | (values > upper)
    count = int(mask.sum())
    return {"q1": q1, "q3": q3, "iqr": float(iqr),
            "lower_bound": float(lower), "upper_bound": float(upper),
            "outlier_count": count,
            "outlier_percent": float(count / len(values) * 100),
            "valid_count": int(len(values))}


def cap_outliers_iqr(series: pd.Series, multiplier: float = 1.5) -> pd.Series:
    """Return a copy of a numeric Series with values clipped to IQR bounds."""
    result = pd.to_numeric(series, errors="coerce").copy()
    report = iqr_outlier_report(result, multiplier=multiplier)
    if report["valid_count"] == 0:
        return result
    return result.clip(lower=report["lower_bound"], upper=report["upper_bound"])


def numeric_quality_summary(data: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """Summarise valid, missing, negative and zero values for requested columns."""
    rows = []
    for column in columns:
        if column not in data.columns:
            continue
        values = pd.to_numeric(data[column], errors="coerce")
        rows.append({
            "column": column,
            "valid_count": int(values.notna().sum()),
            "missing_count": int(values.isna().sum()),
            "negative_count": int((values < 0).sum()),
            "zero_count": int((values == 0).sum()),
        })
    return pd.DataFrame(rows)
