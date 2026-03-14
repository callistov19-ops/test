"""
Model Management Module
======================
Handles model training, prediction, and persistence.

OOP Principles Applied:
- Inheritance: BaseModel abstract class
- Polymorphism: Different model implementations
- Factory Pattern: Model creation
"""

import logging
from abc import ABC, abstractmethod
from typing import Optional, Dict, Any, Tuple
import pickle
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
from exceptions import ModelTrainingError, PredictionError

logger = logging.getLogger(__name__)


class BaseModel(ABC):
    """Abstract base class for all models."""

    def __init__(self, name: str):
        """
        Initialize base model.

        Args:
            name: Model name
        """
        self.name = name
        self.model: Optional[Any] = None
        self.is_trained = False
        self.training_history = {}

    @abstractmethod
    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> None:
        """Train the model."""
        pass

    @abstractmethod
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions."""
        pass

    def save(self, filepath: str) -> None:
        """Save model to file."""
        try:
            Path(filepath).parent.mkdir(parents=True, exist_ok=True)
            with open(filepath, "wb") as f:
                pickle.dump(self.model, f)
            logger.info(f"Model saved to {filepath}")
        except Exception as e:
            raise ModelTrainingError(self.name, f"Save failed: {str(e)}")

    def load(self, filepath: str) -> None:
        """Load model from file."""
        try:
            with open(filepath, "rb") as f:
                self.model = pickle.load(f)
            self.is_trained = True
            logger.info(f"Model loaded from {filepath}")
        except Exception as e:
            raise ModelTrainingError(self.name, f"Load failed: {str(e)}")

    def __repr__(self) -> str:
        """String representation."""
        return f"{self.name}(trained={self.is_trained})"


class LinearRegressionModel(BaseModel):
    """Linear Regression model implementation."""

    def __init__(self, **kwargs):
        """Initialize Linear Regression."""
        super().__init__("LinearRegression")
        self.model = LinearRegression(**kwargs)

    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> None:
        """Train linear regression model."""
        try:
            if len(X_train) < 2:
                raise ValueError("Need at least 2 samples for training")

            self.model.fit(X_train, y_train)
            self.is_trained = True
            self.training_history["samples"] = len(X_train)
            self.training_history["features"] = X_train.shape[1]

            logger.info(
                f"LinearRegression trained on {len(X_train)} samples "
                f"with {X_train.shape[1]} features"
            )

        except Exception as e:
            raise ModelTrainingError(self.name, str(e))

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions."""
        if not self.is_trained:
            raise PredictionError("Model not trained yet")

        try:
            return self.model.predict(X)
        except Exception as e:
            raise PredictionError(f"Prediction failed: {str(e)}")

    def get_coefficients(self) -> Dict[str, float]:
        """Get model coefficients."""
        if not self.is_trained:
            return {}
        return {"intercept": self.model.intercept_}


class RandomForestModel(BaseModel):
    """Random Forest Regression model implementation."""

    def __init__(self, **kwargs):
        """Initialize Random Forest."""
        super().__init__("RandomForest")
        default_params = {
            "n_estimators": 100,
            "max_depth": 20,
            "min_samples_split": 5,
            "random_state": 42,
            "n_jobs": -1,
        }
        default_params.update(kwargs)
        self.model = RandomForestRegressor(**default_params)

    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> None:
        """Train Random Forest model."""
        try:
            if len(X_train) < 2:
                raise ValueError("Need at least 2 samples for training")

            self.model.fit(X_train, y_train)
            self.is_trained = True
            self.training_history["samples"] = len(X_train)
            self.training_history["features"] = X_train.shape[1]
            self.training_history["n_estimators"] = self.model.n_estimators

            logger.info(
                f"RandomForest trained on {len(X_train)} samples "
                f"with {X_train.shape[1]} features"
            )

        except Exception as e:
            raise ModelTrainingError(self.name, str(e))

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions."""
        if not self.is_trained:
            raise PredictionError("Model not trained yet")

        try:
            return self.model.predict(X)
        except Exception as e:
            raise PredictionError(f"Prediction failed: {str(e)}")

    def get_feature_importance(self, feature_names: Optional[list] = None) -> Dict[str, float]:
        """Get feature importance scores."""
        if not self.is_trained:
            return {}

        importances = self.model.feature_importances_
        if feature_names:
            return dict(zip(feature_names, importances))
        return {f"feature_{i}": imp for i, imp in enumerate(importances)}


class GradientBoostingModel(BaseModel):
    """Gradient Boosting Regression model implementation."""

    def __init__(self, **kwargs):
        """Initialize Gradient Boosting."""
        super().__init__("GradientBoosting")
        default_params = {
            "n_estimators": 100,
            "learning_rate": 0.1,
            "max_depth": 5,
            "random_state": 42,
        }
        default_params.update(kwargs)
        self.model = GradientBoostingRegressor(**default_params)

    def train(self, X_train: np.ndarray, y_train: np.ndarray) -> None:
        """Train Gradient Boosting model."""
        try:
            if len(X_train) < 2:
                raise ValueError("Need at least 2 samples for training")

            self.model.fit(X_train, y_train)
            self.is_trained = True
            self.training_history["samples"] = len(X_train)
            self.training_history["features"] = X_train.shape[1]
            self.training_history["n_estimators"] = self.model.n_estimators

            logger.info(
                f"GradientBoosting trained on {len(X_train)} samples "
                f"with {X_train.shape[1]} features"
            )

        except Exception as e:
            raise ModelTrainingError(self.name, str(e))

    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions."""
        if not self.is_trained:
            raise PredictionError("Model not trained yet")

        try:
            return self.model.predict(X)
        except Exception as e:
            raise PredictionError(f"Prediction failed: {str(e)}")

    def get_feature_importance(self, feature_names: Optional[list] = None) -> Dict[str, float]:
        """Get feature importance scores."""
        if not self.is_trained:
            return {}

        importances = self.model.feature_importances_
        if feature_names:
            return dict(zip(feature_names, importances))
        return {f"feature_{i}": imp for i, imp in enumerate(importances)}


class ModelManager:
    """Manager for handling multiple models (Factory + Facade pattern)."""

    def __init__(self):
        """Initialize model manager."""
        self.models: Dict[str, BaseModel] = {}

    def create_model(self, model_type: str, **kwargs) -> BaseModel:
        """
        Create a new model instance.

        Args:
            model_type: 'linear_regression', 'random_forest', or 'gradient_boosting'
            **kwargs: Model-specific parameters

        Returns:
            Model instance
        """
        try:
            if model_type == "linear_regression":
                model = LinearRegressionModel(**kwargs)
            elif model_type == "random_forest":
                model = RandomForestModel(**kwargs)
            elif model_type == "gradient_boosting":
                model = GradientBoostingModel(**kwargs)
            else:
                raise ValueError(f"Unknown model type: {model_type}")

            self.models[model_type] = model
            logger.info(f"Created model: {model_type}")
            return model

        except Exception as e:
            raise ModelTrainingError(model_type, str(e))

    def get_model(self, model_type: str) -> Optional[BaseModel]:
        """Get existing model."""
        return self.models.get(model_type)

    def train_model(
        self, model_type: str, X_train: np.ndarray, y_train: np.ndarray
    ) -> BaseModel:
        """Train a model."""
        model = self.get_model(model_type)
        if model is None:
            model = self.create_model(model_type)

        model.train(X_train, y_train)
        return model

    def predict(self, model_type: str, X: np.ndarray) -> np.ndarray:
        """Make predictions with a trained model."""
        model = self.get_model(model_type)
        if model is None or not model.is_trained:
            raise PredictionError(f"Model '{model_type}' not trained")

        return model.predict(X)

    def get_all_models(self) -> Dict[str, BaseModel]:
        """Get all registered models."""
        return self.models.copy()
