"""
Feature Engineering Module
==========================
Handles feature creation, selection, and transformation.

Paradigm:
- Mix of OOP and Functional programming
- Pure functions for feature transformations
- Class for managing feature pipeline
"""

import logging
from typing import List, Dict, Any, Optional
import numpy as np
import pandas as pd
from sklearn.preprocessing import PolynomialFeatures
from exceptions import FeatureEngineeringError

logger = logging.getLogger(__name__)


# Functional Programming Approach: Pure functions for transformations
def create_polynomial_features_fp(X: np.ndarray, degree: int = 2) -> np.ndarray:
    """
    Pure function to create polynomial features.

    Args:
        X: Input array
        degree: Polynomial degree

    Returns:
        Array with polynomial features
    """
    try:
        poly = PolynomialFeatures(degree=degree, include_bias=False)
        return poly.fit_transform(X)
    except Exception as e:
        raise FeatureEngineeringError("polynomial_features", str(e))


def create_interaction_features_fp(df: pd.DataFrame, columns: List[str]) -> pd.DataFrame:
    """
    Pure function to create interaction features.

    Args:
        df: Input DataFrame
        columns: Columns to create interactions from

    Returns:
        DataFrame with interaction features added
    """
    try:
        df_copy = df.copy()

        for i in range(len(columns)):
            for j in range(i + 1, len(columns)):
                col1, col2 = columns[i], columns[j]
                if col1 in df_copy.columns and col2 in df_copy.columns:
                    df_copy[f"{col1}_x_{col2}"] = df_copy[col1] * df_copy[col2]

        return df_copy

    except Exception as e:
        raise FeatureEngineeringError("interaction_features", str(e))


def calculate_correlation_fp(df: pd.DataFrame, target: str) -> Dict[str, float]:
    """
    Pure function to calculate feature correlation with target.

    Args:
        df: DataFrame
        target: Target column name

    Returns:
        Dictionary of correlations
    """
    try:
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if target not in numeric_cols:
            raise ValueError(f"Target '{target}' not numeric")

        correlations = df[numeric_cols].corr()[target].drop(target)
        return correlations.to_dict()

    except Exception as e:
        raise FeatureEngineeringError("correlation", str(e))


# OOP Approach: Class for feature engineering pipeline
class FeatureEngineer:
    """
    Feature engineering pipeline manager.

    Combines OOP structure with functional transformations.
    """

    def __init__(self):
        """Initialize feature engineer."""
        self.original_features: Optional[List[str]] = None
        self.engineered_features: List[str] = []
        self.feature_importance: Dict[str, float] = {}

    def select_features_by_variance(
        self, X: pd.DataFrame, threshold: float = 0.01
    ) -> List[str]:
        """
        Select features with variance above threshold.

        Args:
            X: Feature DataFrame
            threshold: Variance threshold

        Returns:
            List of selected feature names
        """
        try:
            numeric_cols = X.select_dtypes(include=[np.number]).columns
            variances = X[numeric_cols].var()
            selected = variances[variances > threshold].index.tolist()

            logger.info(f"Selected {len(selected)} features by variance")
            return selected

        except Exception as e:
            raise FeatureEngineeringError("variance_selection", str(e))

    def select_features_by_correlation(
        self, X: pd.DataFrame, y: np.ndarray, n_features: int = 10
    ) -> List[str]:
        """
        Select top N features by correlation with target.

        Args:
            X: Feature DataFrame
            y: Target values
            n_features: Number of features to select

        Returns:
            List of selected feature names
        """
        try:
            X_with_target = X.copy()
            X_with_target["__target__"] = y

            numeric_cols = X_with_target.select_dtypes(include=[np.number]).columns
            correlations = X_with_target[numeric_cols].corr()["__target__"].drop("__target__")
            correlations = correlations.abs().sort_values(ascending=False)

            selected = correlations.head(n_features).index.tolist()

            logger.info(f"Selected {len(selected)} top correlated features")
            return selected

        except Exception as e:
            raise FeatureEngineeringError("correlation_selection", str(e))

    def create_polynomial_features(self, X: np.ndarray, degree: int = 2) -> np.ndarray:
        """
        Create polynomial features (wraps functional approach).

        Args:
            X: Input array
            degree: Polynomial degree

        Returns:
            Array with polynomial features
        """
        return create_polynomial_features_fp(X, degree)

    def create_interaction_features(
        self, df: pd.DataFrame, columns: List[str]
    ) -> pd.DataFrame:
        """
        Create interaction features (wraps functional approach).

        Args:
            df: Input DataFrame
            columns: Columns to interact

        Returns:
            DataFrame with interactions
        """
        return create_interaction_features_fp(df, columns)

    def calculate_feature_statistics(self, X: pd.DataFrame) -> Dict[str, Any]:
        """
        Calculate comprehensive feature statistics.

        Args:
            X: Feature DataFrame

        Returns:
            Dictionary of statistics
        """
        try:
            numeric_cols = X.select_dtypes(include=[np.number]).columns

            stats = {
                "n_features": len(X.columns),
                "n_numeric": len(numeric_cols),
                "n_categorical": len(X.columns) - len(numeric_cols),
                "missing_values": X.isnull().sum().sum(),
                "duplicates": len(X) - len(X.drop_duplicates()),
                "feature_stats": X[numeric_cols].describe().to_dict(),
            }

            return stats

        except Exception as e:
            raise FeatureEngineeringError("statistics", str(e))

    def filter_low_variance_features(
        self, X: pd.DataFrame, threshold: float = 0.01
    ) -> pd.DataFrame:
        """
        Remove features with low variance.

        Args:
            X: Feature DataFrame
            threshold: Variance threshold

        Returns:
            DataFrame with low variance features removed
        """
        try:
            numeric_cols = X.select_dtypes(include=[np.number]).columns
            high_variance_cols = [
                col for col in numeric_cols if X[col].var() > threshold
            ]

            # Add categorical columns
            categorical_cols = X.select_dtypes(include=["object"]).columns
            all_cols = high_variance_cols + list(categorical_cols)

            X_filtered = X[all_cols]
            removed = len(X.columns) - len(X_filtered.columns)

            logger.info(f"Removed {removed} low-variance features")
            return X_filtered

        except Exception as e:
            raise FeatureEngineeringError("variance_filtering", str(e))

    def get_feature_report(self, X: pd.DataFrame, y: Optional[np.ndarray] = None) -> pd.DataFrame:
        """
        Generate comprehensive feature report.

        Args:
            X: Feature DataFrame
            y: Optional target values

        Returns:
            Report DataFrame
        """
        try:
            numeric_cols = X.select_dtypes(include=[np.number]).columns
            report_data = []

            for col in numeric_cols:
                row = {
                    "feature": col,
                    "dtype": X[col].dtype,
                    "missing": X[col].isnull().sum(),
                    "unique": X[col].nunique(),
                    "mean": X[col].mean(),
                    "std": X[col].std(),
                    "min": X[col].min(),
                    "max": X[col].max(),
                }

                if y is not None:
                    correlation = np.corrcoef(X[col].fillna(X[col].mean()), y)[0, 1]
                    row["correlation_with_target"] = correlation

                report_data.append(row)

            report_df = pd.DataFrame(report_data)
            logger.info(f"Generated report for {len(report_df)} features")

            return report_df

        except Exception as e:
            raise FeatureEngineeringError("report", str(e))

    def __repr__(self) -> str:
        """String representation."""
        return (
            f"FeatureEngineer(original={len(self.original_features) if self.original_features else 0}, "
            f"engineered={len(self.engineered_features)})"
        )
