"""
Data Preprocessing Module
=========================
Handles data transformation, normalization, and cleaning.

OOP Principles Applied:
- Strategy Pattern: Different strategies for handling missing values
- Composition: Uses sklearn scalers and encoders
"""

import logging
from typing import List, Tuple, Dict, Any, Optional
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler, MinMaxScaler, LabelEncoder
from sklearn.model_selection import train_test_split
from exceptions import PreprocessingError, DataValidationError

logger = logging.getLogger(__name__)


class Preprocessor:
    """
    Data preprocessing pipeline.

    Attributes:
        scaler: Feature scaler instance
        encoders: Dictionary of categorical encoders
    """

    def __init__(self, scaler_type: str = "standard"):
        """
        Initialize Preprocessor.

        Args:
            scaler_type: 'standard' for StandardScaler or 'minmax' for MinMaxScaler
        """
        if scaler_type == "standard":
            self.scaler = StandardScaler()
        elif scaler_type == "minmax":
            self.scaler = MinMaxScaler()
        else:
            raise ValueError(f"Unknown scaler type: {scaler_type}")

        self.encoders: Dict[str, LabelEncoder] = {}
        self.numeric_columns: List[str] = []
        self.categorical_columns: List[str] = []
        self.is_fitted = False

    def fit(self, X: pd.DataFrame, y: Optional[pd.Series] = None) -> "Preprocessor":
        """
        Fit preprocessor on training data.

        Args:
            X: Feature DataFrame
            y: Optional target Series

        Returns:
            Self for method chaining
        """
        try:
            self.numeric_columns = list(
                X.select_dtypes(include=[np.number]).columns
            )
            self.categorical_columns = list(
                X.select_dtypes(include=["object"]).columns
            )

            # Fit scaler on numeric columns
            if self.numeric_columns:
                self.scaler.fit(X[self.numeric_columns])

            # Fit encoders on categorical columns
            for col in self.categorical_columns:
                encoder = LabelEncoder()
                encoder.fit(X[col].astype(str))
                self.encoders[col] = encoder

            self.is_fitted = True
            logger.info(
                f"Preprocessor fitted: {len(self.numeric_columns)} numeric, "
                f"{len(self.categorical_columns)} categorical columns"
            )

            return self

        except Exception as e:
            raise PreprocessingError("fit", str(e))

    def transform(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Transform data using fitted preprocessor.

        Args:
            X: Feature DataFrame to transform

        Returns:
            Transformed DataFrame
        """
        if not self.is_fitted:
            raise PreprocessingError("transform", "Preprocessor not fitted yet")

        try:
            X_transformed = X.copy()

            # Scale numeric features
            if self.numeric_columns:
                X_transformed[self.numeric_columns] = self.scaler.transform(
                    X[self.numeric_columns]
                )

            # Encode categorical features
            for col in self.categorical_columns:
                if col in self.encoders:
                    X_transformed[col] = self.encoders[col].transform(
                        X[col].astype(str)
                    )

            logger.info(f"Transformed data shape: {X_transformed.shape}")
            return X_transformed

        except Exception as e:
            raise PreprocessingError("transform", str(e))

    def fit_transform(self, X: pd.DataFrame, y: Optional[pd.Series] = None) -> pd.DataFrame:
        """Fit and transform in one step."""
        return self.fit(X, y).transform(X)

    def handle_missing_values(
        self, X: pd.DataFrame, strategy: str = "mean"
    ) -> pd.DataFrame:
        """
        Handle missing values in data.

        Args:
            X: DataFrame with potential missing values
            strategy: 'mean', 'median', 'forward_fill', or 'drop'

        Returns:
            DataFrame with handled missing values
        """
        try:
            X_processed = X.copy()

            if strategy == "drop":
                X_processed = X_processed.dropna()
                logger.info(f"Dropped rows with missing values: new shape {X_processed.shape}")

            elif strategy in ["mean", "median"]:
                numeric_cols = X_processed.select_dtypes(include=[np.number]).columns
                for col in numeric_cols:
                    if X_processed[col].isnull().any():
                        if strategy == "mean":
                            X_processed[col].fillna(
                                X_processed[col].mean(), inplace=True
                            )
                        else:  # median
                            X_processed[col].fillna(
                                X_processed[col].median(), inplace=True
                            )
                logger.info(f"Filled missing values using {strategy} strategy")

            elif strategy == "forward_fill":
                X_processed.fillna(method="ffill", inplace=True)
                X_processed.fillna(method="bfill", inplace=True)
                logger.info("Filled missing values using forward and backward fill")

            return X_processed

        except Exception as e:
            raise PreprocessingError("handle_missing_values", str(e))

    def detect_outliers(
        self, X: pd.DataFrame, method: str = "iqr", threshold: float = 1.5
    ) -> Tuple[pd.DataFrame, pd.Series]:
        """
        Detect outliers using IQR or Z-score method.

        Args:
            X: DataFrame
            method: 'iqr' or 'zscore'
            threshold: IQR multiplier (1.5) or z-score threshold (3)

        Returns:
            Tuple of (data, outlier_mask)
        """
        try:
            numeric_cols = X.select_dtypes(include=[np.number]).columns
            outlier_mask = pd.Series(False, index=X.index)

            if method == "iqr":
                for col in numeric_cols:
                    Q1 = X[col].quantile(0.25)
                    Q3 = X[col].quantile(0.75)
                    IQR = Q3 - Q1
                    lower = Q1 - threshold * IQR
                    upper = Q3 + threshold * IQR
                    outlier_mask |= (X[col] < lower) | (X[col] > upper)

            elif method == "zscore":
                from scipy import stats
                z_scores = np.abs(stats.zscore(X[numeric_cols], nan_policy="omit"))
                outlier_mask = (z_scores > threshold).any(axis=1)

            num_outliers = outlier_mask.sum()
            logger.info(f"Detected {num_outliers} outliers ({100*num_outliers/len(X):.2f}%)")

            return X, outlier_mask

        except Exception as e:
            raise PreprocessingError("detect_outliers", str(e))

    def remove_duplicates(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Remove duplicate rows.

        Args:
            X: DataFrame

        Returns:
            DataFrame with duplicates removed
        """
        try:
            X_dedup = X.drop_duplicates()
            num_removed = len(X) - len(X_dedup)
            if num_removed > 0:
                logger.info(f"Removed {num_removed} duplicate rows")
            return X_dedup

        except Exception as e:
            raise PreprocessingError("remove_duplicates", str(e))

    def split_train_test(
        self, X: pd.DataFrame, y: np.ndarray, test_size: float = 0.2, random_state: int = 42
    ) -> Tuple[pd.DataFrame, pd.DataFrame, np.ndarray, np.ndarray]:
        """
        Split data into training and testing sets.

        Args:
            X: Features
            y: Target
            test_size: Proportion of test set
            random_state: Random seed

        Returns:
            Tuple of (X_train, X_test, y_train, y_test)
        """
        try:
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=test_size, random_state=random_state
            )

            logger.info(
                f"Split data: train {X_train.shape}, test {X_test.shape}"
            )

            return X_train, X_test, y_train, y_test

        except Exception as e:
            raise PreprocessingError("split_train_test", str(e))

    def get_feature_dtypes(self) -> Dict[str, str]:
        """Get data types of processed features."""
        return {
            "numeric": self.numeric_columns,
            "categorical": self.categorical_columns,
        }

    def __repr__(self) -> str:
        """String representation."""
        return (
            f"Preprocessor(fitted={self.is_fitted}, "
            f"numeric={len(self.numeric_columns)}, "
            f"categorical={len(self.categorical_columns)})"
        )
