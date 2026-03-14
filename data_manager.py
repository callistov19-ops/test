"""
Data Management Module
======================
Handles data loading, validation, and basic statistics.

OOP Principles Applied:
- Encapsulation: Private methods for internal operations
- Single Responsibility: Focused on data operations only
"""

import logging
from typing import Optional, Tuple, Dict, Any
from pathlib import Path
import pandas as pd
import numpy as np
from exceptions import DataLoadError, DataValidationError

logger = logging.getLogger(__name__)


class DataManager:
    """
    Manages data loading, validation, and basic operations.

    Attributes:
        data (pd.DataFrame): Loaded dataset
        file_path (Path): Path to data source
        target_column (str): Name of target column
    """

    def __init__(self, target_column: str = "price"):
        """
        Initialize DataManager.

        Args:
            target_column: Name of the target variable column
        """
        self.data: Optional[pd.DataFrame] = None
        self.file_path: Optional[Path] = None
        self.target_column: str = target_column
        self._original_data: Optional[pd.DataFrame] = None

    def load_data(self, file_path: str, **kwargs) -> pd.DataFrame:
        """
        Load data from CSV file with error handling.

        Args:
            file_path: Path to CSV file
            **kwargs: Additional arguments for pd.read_csv()

        Returns:
            Loaded DataFrame

        Raises:
            DataLoadError: If file doesn't exist or is corrupted
        """
        try:
            path = Path(file_path)

            if not path.exists():
                raise DataLoadError(file_path, "File not found")

            self.data = pd.read_csv(path, **kwargs)
            self.file_path = path
            self._original_data = self.data.copy()

            logger.info(f"Successfully loaded data from {file_path}")
            logger.info(f"Shape: {self.data.shape}, Columns: {list(self.data.columns)}")

            return self.data

        except pd.errors.ParserError as e:
            raise DataLoadError(file_path, f"File parsing error: {str(e)}")
        except Exception as e:
            raise DataLoadError(file_path, str(e))

    def validate_data(self) -> Dict[str, Any]:
        """
        Validate loaded data for quality and consistency.

        Returns:
            Dictionary with validation results

        Raises:
            DataValidationError: If critical validation fails
        """
        if self.data is None:
            raise DataValidationError("No data loaded")

        validation_results = {
            "rows": len(self.data),
            "columns": len(self.data.columns),
            "dtypes": self.data.dtypes.to_dict(),
            "missing_values": self.data.isnull().sum().to_dict(),
            "duplicates": len(self.data) - len(self.data.drop_duplicates()),
        }

        # Check for target column
        if self.target_column not in self.data.columns:
            raise DataValidationError(
                f"Target column '{self.target_column}' not found in data"
            )

        # Check for sufficient data
        if len(self.data) < 10:
            raise DataValidationError(
                f"Insufficient data: {len(self.data)} rows (minimum 10 required)"
            )

        logger.info("Data validation passed")
        return validation_results

    def get_statistics(self) -> Dict[str, Any]:
        """
        Get descriptive statistics of the dataset.

        Returns:
            Dictionary containing statistical summary
        """
        if self.data is None:
            raise DataValidationError("No data loaded")

        numeric_cols = self.data.select_dtypes(include=[np.number]).columns
        stats = {
            "numeric_columns": list(numeric_cols),
            "categorical_columns": list(
                self.data.select_dtypes(include=["object"]).columns
            ),
            "summary": self.data[numeric_cols].describe().to_dict(),
            "correlation_with_target": (
                self.data[numeric_cols].corr()[self.target_column]
                .sort_values(ascending=False)
                .to_dict()
                if self.target_column in numeric_cols
                else {}
            ),
        }

        logger.info("Statistics calculated successfully")
        return stats

    def check_missing_values(self) -> pd.DataFrame:
        """
        Check and report missing values.

        Returns:
            DataFrame with missing value analysis
        """
        if self.data is None:
            raise DataValidationError("No data loaded")

        missing_analysis = pd.DataFrame(
            {
                "Column": self.data.columns,
                "Missing_Count": self.data.isnull().sum().values,
                "Missing_Percentage": (
                    self.data.isnull().sum().values / len(self.data) * 100
                ),
            }
        )

        missing_analysis = missing_analysis[missing_analysis["Missing_Count"] > 0]

        logger.info(f"Found {len(missing_analysis)} columns with missing values")
        return missing_analysis

    def get_shape(self) -> Tuple[int, int]:
        """Get shape of data."""
        if self.data is None:
            raise DataValidationError("No data loaded")
        return self.data.shape

    def get_columns(self) -> list:
        """Get list of column names."""
        if self.data is None:
            raise DataValidationError("No data loaded")
        return list(self.data.columns)

    def get_target(self) -> Optional[np.ndarray]:
        """Get target variable values."""
        if self.data is None:
            raise DataValidationError("No data loaded")
        if self.target_column not in self.data.columns:
            raise DataValidationError(f"Target column '{self.target_column}' not found")
        return self.data[self.target_column].values

    def get_features_dataframe(self) -> pd.DataFrame:
        """Get features (excluding target column)."""
        if self.data is None:
            raise DataValidationError("No data loaded")
        return self.data.drop(columns=[self.target_column], errors="ignore")

    def reset_data(self) -> None:
        """Reset data to original state."""
        if self._original_data is not None:
            self.data = self._original_data.copy()
            logger.info("Data reset to original state")

    def export_data(self, output_path: str, **kwargs) -> None:
        """
        Export data to CSV file.

        Args:
            output_path: Path for output CSV
            **kwargs: Additional arguments for pd.to_csv()
        """
        if self.data is None:
            raise DataValidationError("No data loaded")

        try:
            self.data.to_csv(output_path, **kwargs)
            logger.info(f"Data exported to {output_path}")
        except Exception as e:
            raise DataLoadError(output_path, f"Export failed: {str(e)}")

    def __repr__(self) -> str:
        """String representation of DataManager."""
        if self.data is None:
            return "DataManager(data=None)"
        return f"DataManager(shape={self.data.shape}, target='{self.target_column}')"
