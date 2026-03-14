"""
Configuration Module for REPP System
====================================
Centralized configuration management.
"""

from dataclasses import dataclass
from typing import Dict, List, Any
import os
from pathlib import Path


@dataclass
class DataConfig:
    """Configuration for data loading and processing."""

    test_size: float = 0.2
    random_state: int = 42
    missing_value_threshold: float = 0.3  # Drop columns with >30% missing
    outlier_method: str = "iqr"  # 'iqr' or 'zscore'
    outlier_threshold: float = 1.5  # IQR multiplier


@dataclass
class PreprocessingConfig:
    """Configuration for preprocessing pipeline."""

    scaler_type: str = "standard"  # 'standard' or 'minmax'
    handle_outliers: bool = True
    encode_method: str = "onehot"  # 'onehot' or 'label'
    remove_duplicates: bool = True


@dataclass
class ModelConfig:
    """Configuration for model training."""

    models: List[str] = None
    linear_regression_params: Dict[str, Any] = None
    random_forest_params: Dict[str, Any] = None
    gradient_boosting_params: Dict[str, Any] = None

    def __post_init__(self):
        if self.models is None:
            self.models = ["linear_regression", "random_forest"]

        if self.linear_regression_params is None:
            self.linear_regression_params = {
                "fit_intercept": True,
                "n_jobs": -1,
            }

        if self.random_forest_params is None:
            self.random_forest_params = {
                "n_estimators": 100,
                "max_depth": 20,
                "min_samples_split": 5,
                "random_state": 42,
                "n_jobs": -1,
            }

        if self.gradient_boosting_params is None:
            self.gradient_boosting_params = {
                "n_estimators": 100,
                "learning_rate": 0.1,
                "max_depth": 5,
                "random_state": 42,
            }


@dataclass
class ApplicationConfig:
    """Main application configuration."""

    project_name: str = "Real Estate Price Prediction"
    version: str = "1.0.0"
    debug: bool = False
    log_level: str = "INFO"

    # Data paths
    data_dir: Path = None
    models_dir: Path = None
    output_dir: Path = None

    # Sub-configurations
    data_config: DataConfig = None
    preprocessing_config: PreprocessingConfig = None
    model_config: ModelConfig = None

    def __post_init__(self):
        # Set default paths relative to project root
        if self.data_dir is None:
            self.data_dir = Path(__file__).parent / "data"
        if self.models_dir is None:
            self.models_dir = Path(__file__).parent / "models"
        if self.output_dir is None:
            self.output_dir = Path(__file__).parent / "output"

        # Create directories if they don't exist
        for directory in [self.data_dir, self.models_dir, self.output_dir]:
            directory.mkdir(parents=True, exist_ok=True)

        # Initialize sub-configurations if not already done
        if self.data_config is None:
            self.data_config = DataConfig()
        if self.preprocessing_config is None:
            self.preprocessing_config = PreprocessingConfig()
        if self.model_config is None:
            self.model_config = ModelConfig()

    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary."""
        return {
            "project_name": self.project_name,
            "version": self.version,
            "debug": self.debug,
            "log_level": self.log_level,
        }


# Global configuration instance
config = ApplicationConfig()
