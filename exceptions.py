"""
Custom Exceptions for REPP System
==================================
Defines all custom exceptions used throughout the application.
"""


class DataScienceException(Exception):
    """Base exception for all data science operations."""
    pass


class DataLoadError(DataScienceException):
    """Raised when data loading operation fails."""

    def __init__(self, file_path: str, reason: str):
        self.file_path = file_path
        self.reason = reason
        super().__init__(
            f"Failed to load data from '{file_path}': {reason}"
        )


class DataValidationError(DataScienceException):
    """Raised when data validation fails."""

    def __init__(self, message: str, column: str = None):
        self.message = message
        self.column = column
        if column:
            super().__init__(f"Validation error in column '{column}': {message}")
        else:
            super().__init__(f"Validation error: {message}")


class PreprocessingError(DataScienceException):
    """Raised when data preprocessing fails."""

    def __init__(self, step: str, message: str):
        self.step = step
        super().__init__(f"Preprocessing error at step '{step}': {message}")


class ModelTrainingError(DataScienceException):
    """Raised when model training fails."""

    def __init__(self, model_name: str, message: str):
        self.model_name = model_name
        super().__init__(f"Training error for model '{model_name}': {message}")


class PredictionError(DataScienceException):
    """Raised when prediction fails."""

    def __init__(self, message: str):
        super().__init__(f"Prediction error: {message}")


class FeatureEngineeringError(DataScienceException):
    """Raised when feature engineering fails."""

    def __init__(self, operation: str, message: str):
        self.operation = operation
        super().__init__(f"Feature engineering error in '{operation}': {message}")


class EvaluationError(DataScienceException):
    """Raised when model evaluation fails."""

    def __init__(self, metric: str, message: str):
        self.metric = metric
        super().__init__(f"Evaluation error for metric '{metric}': {message}")
