"""
Model Evaluation Module
======================
Evaluates model performance using various metrics.

OOP Principles Applied:
- Single Responsibility: Only handles evaluation logic
- Composition: Works with model predictions
"""

import logging
from typing import Dict, Any, Tuple
import numpy as np
import pandas as pd
from sklearn.metrics import (
    mean_squared_error,
    mean_absolute_error,
    r2_score,
    mean_absolute_percentage_error,
)
from exceptions import EvaluationError

logger = logging.getLogger(__name__)


class ModelEvaluator:
    """
    Evaluates model predictions against actual values.

    Attributes:
        metrics: Dictionary to store calculated metrics
    """

    def __init__(self):
        """Initialize evaluator."""
        self.metrics: Dict[str, float] = {}
        self.predictions: np.ndarray = None
        self.actual: np.ndarray = None

    def evaluate(self, y_true: np.ndarray, y_pred: np.ndarray) -> Dict[str, float]:
        """
        Evaluate predictions using multiple metrics.

        Args:
            y_true: Actual values
            y_pred: Predicted values

        Returns:
            Dictionary of metric values
        """
        try:
            if len(y_true) != len(y_pred):
                raise EvaluationError("evaluate", "Predictions and actual values have different lengths")

            self.actual = y_true
            self.predictions = y_pred

            self.metrics = {
                "mse": self.calculate_mse(y_true, y_pred),
                "rmse": self.calculate_rmse(y_true, y_pred),
                "mae": self.calculate_mae(y_true, y_pred),
                "r2_score": self.calculate_r2_score(y_true, y_pred),
                "mape": self.calculate_mape(y_true, y_pred),
            }

            logger.info(f"Evaluation completed: {self.metrics}")
            return self.metrics

        except Exception as e:
            raise EvaluationError("evaluate", str(e))

    @staticmethod
    def calculate_mse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate Mean Squared Error."""
        try:
            return float(mean_squared_error(y_true, y_pred))
        except Exception as e:
            raise EvaluationError("mse", str(e))

    @staticmethod
    def calculate_rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate Root Mean Squared Error."""
        try:
            mse = mean_squared_error(y_true, y_pred)
            return float(np.sqrt(mse))
        except Exception as e:
            raise EvaluationError("rmse", str(e))

    @staticmethod
    def calculate_mae(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate Mean Absolute Error."""
        try:
            return float(mean_absolute_error(y_true, y_pred))
        except Exception as e:
            raise EvaluationError("mae", str(e))

    @staticmethod
    def calculate_r2_score(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate R² Score (Coefficient of Determination)."""
        try:
            return float(r2_score(y_true, y_pred))
        except Exception as e:
            raise EvaluationError("r2_score", str(e))

    @staticmethod
    def calculate_mape(y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """Calculate Mean Absolute Percentage Error."""
        try:
            return float(mean_absolute_percentage_error(y_true, y_pred))
        except Exception as e:
            raise EvaluationError("mape", str(e))

    def calculate_residuals(self) -> np.ndarray:
        """Calculate residuals (actual - predicted)."""
        if self.actual is None or self.predictions is None:
            raise EvaluationError("residuals", "No predictions to evaluate")

        return self.actual - self.predictions

    def get_metrics_summary(self) -> pd.DataFrame:
        """Get metrics as a formatted DataFrame."""
        if not self.metrics:
            raise EvaluationError("summary", "No metrics calculated yet")

        summary = pd.DataFrame(
            {
                "Metric": list(self.metrics.keys()),
                "Value": list(self.metrics.values()),
            }
        )

        return summary

    def compare_models(
        self, models_predictions: Dict[str, np.ndarray], y_true: np.ndarray
    ) -> pd.DataFrame:
        """
        Compare multiple models' predictions.

        Args:
            models_predictions: Dict of {model_name: predictions}
            y_true: Actual values

        Returns:
            DataFrame comparing models
        """
        try:
            results = []

            for model_name, y_pred in models_predictions.items():
                metrics = self.evaluate(y_true, y_pred)
                metrics["model"] = model_name
                results.append(metrics)

            comparison_df = pd.DataFrame(results)
            logger.info(f"Compared {len(results)} models")

            return comparison_df[["model", "r2_score", "rmse", "mae", "mape"]]

        except Exception as e:
            raise EvaluationError("compare_models", str(e))

    def get_best_metric_model(
        self, comparison_df: pd.DataFrame, metric: str = "r2_score"
    ) -> Tuple[str, float]:
        """
        Get best model based on a metric.

        Args:
            comparison_df: Comparison DataFrame from compare_models
            metric: Metric column to optimize

        Returns:
            Tuple of (best_model_name, metric_value)
        """
        if metric not in comparison_df.columns:
            raise EvaluationError("best_metric", f"Metric '{metric}' not found")

        # For r2_score, higher is better; for others (error metrics), lower is better
        if metric == "r2_score":
            best_idx = comparison_df[metric].idxmax()
        else:
            best_idx = comparison_df[metric].idxmin()

        best_model = comparison_df.loc[best_idx, "model"]
        best_value = comparison_df.loc[best_idx, metric]

        return best_model, best_value

    def __repr__(self) -> str:
        """String representation."""
        return (
            f"ModelEvaluator(metrics_calculated={bool(self.metrics)}, "
            f"metrics={len(self.metrics)})"
        )
