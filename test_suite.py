"""
Unit Tests for REPP System
==========================
Comprehensive test suite covering all modules.

Test Strategy:
1. Unit Tests - Test individual functions/methods
2. Integration Tests - Test module interactions
3. Error Handling Tests - Test exception scenarios
4. Data Quality Tests - Test data validation

Run tests with: pytest tests/ -v --cov
"""

import unittest
import numpy as np
import pandas as pd
import tempfile
from pathlib import Path
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data_manager import DataManager
from preprocessor import Preprocessor
from feature_engineer import FeatureEngineer
from model_manager import LinearRegressionModel, RandomForestModel, ModelManager
from evaluator import ModelEvaluator
from exceptions import DataLoadError, DataValidationError, PreprocessingError


class TestDataManager(unittest.TestCase):
    """Test DataManager class."""

    def setUp(self):
        """Create test data."""
        self.dm = DataManager(target_column="price")
        # Create sample dataset
        self.test_data = pd.DataFrame({
            "square_feet": [1000, 1500, 2000, 2500, 3000],
            "bedrooms": [2, 3, 3, 4, 4],
            "price": [100000, 150000, 200000, 300000, 350000],
        })

    def test_data_loading(self):
        """Test data loading from CSV."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
            self.test_data.to_csv(f.name, index=False)
            temp_path = f.name

        try:
            data = self.dm.load_data(temp_path)
            self.assertEqual(data.shape, (5, 3))
            self.assertIsNotNone(self.dm.file_path)
        finally:
            os.unlink(temp_path)

    def test_data_loading_file_not_found(self):
        """Test error handling for missing file."""
        with self.assertRaises(DataLoadError):
            self.dm.load_data("nonexistent_file.csv")

    def test_data_validation_success(self):
        """Test data validation passes with valid data."""
        self.dm.data = self.test_data
        results = self.dm.validate_data()
        self.assertEqual(results["rows"], 5)
        self.assertEqual(results["columns"], 3)

    def test_data_validation_missing_target(self):
        """Test validation fails when target column missing."""
        self.dm.data = self.test_data.drop(columns=["price"])
        with self.assertRaises(DataValidationError):
            self.dm.validate_data()

    def test_get_statistics(self):
        """Test statistics calculation."""
        self.dm.data = self.test_data
        stats = self.dm.get_statistics()
        self.assertIn("numeric_columns", stats)
        self.assertIn("summary", stats)
        self.assertGreater(len(stats["numeric_columns"]), 0)

    def test_missing_values_check(self):
        """Test missing values detection."""
        data_with_missing = self.test_data.copy()
        data_with_missing.loc[0, "square_feet"] = np.nan
        self.dm.data = data_with_missing
        missing = self.dm.check_missing_values()
        self.assertGreater(len(missing), 0)


class TestPreprocessor(unittest.TestCase):
    """Test Preprocessor class."""

    def setUp(self):
        """Create test data."""
        self.X = pd.DataFrame({
            "feature1": [1, 2, 3, 4, 5],
            "feature2": [10, 20, 30, 40, 50],
            "category": ["A", "B", "A", "B", "A"],
        })
        self.y = np.array([10, 20, 30, 40, 50])

    def test_preprocessor_initialization(self):
        """Test preprocessor initialization."""
        pp = Preprocessor(scaler_type="standard")
        self.assertIsNotNone(pp.scaler)
        self.assertFalse(pp.is_fitted)

    def test_fit_transform(self):
        """Test fit and transform operation."""
        pp = Preprocessor()
        X_transformed = pp.fit_transform(self.X)
        self.assertEqual(X_transformed.shape, self.X.shape)
        self.assertTrue(pp.is_fitted)

    def test_handle_missing_values(self):
        """Test missing value handling."""
        X_with_missing = self.X.copy()
        X_with_missing.loc[0, "feature1"] = np.nan
        pp = Preprocessor()
        X_filled = pp.handle_missing_values(X_with_missing, strategy="mean")
        self.assertEqual(X_filled["feature1"].isnull().sum(), 0)

    def test_split_train_test(self):
        """Test train-test split."""
        pp = Preprocessor()
        X_train, X_test, y_train, y_test = pp.split_train_test(
            self.X, self.y, test_size=0.2, random_state=42
        )
        self.assertEqual(len(X_train) + len(X_test), len(self.X))
        self.assertAlmostEqual(len(X_test) / len(self.X), 0.2, places=1)


class TestFeatureEngineer(unittest.TestCase):
    """Test FeatureEngineer class."""

    def setUp(self):
        """Create test data."""
        self.X = pd.DataFrame({
            "feature1": [1, 2, 3, 4, 5],
            "feature2": [2, 4, 6, 8, 10],
            "feature3": [1, 1, 1, 1, 1],  # Low variance
        })
        self.y = np.array([10, 20, 30, 40, 50])

    def test_feature_engineer_initialization(self):
        """Test feature engineer initialization."""
        fe = FeatureEngineer()
        self.assertIsNotNone(fe)
        self.assertEqual(len(fe.engineered_features), 0)

    def test_select_features_by_variance(self):
        """Test variance-based feature selection."""
        fe = FeatureEngineer()
        selected = fe.select_features_by_variance(self.X, threshold=0.01)
        self.assertNotIn("feature3", selected)  # Low variance feature excluded

    def test_feature_statistics(self):
        """Test feature statistics calculation."""
        fe = FeatureEngineer()
        stats = fe.calculate_feature_statistics(self.X)
        self.assertEqual(stats["n_numeric"], 3)
        self.assertIn("feature_stats", stats)


class TestModelManager(unittest.TestCase):
    """Test ModelManager and model classes."""

    def setUp(self):
        """Create test data."""
        np.random.seed(42)
        self.X_train = np.random.randn(20, 3)
        self.y_train = np.random.randn(20)
        self.X_test = np.random.randn(5, 3)

    def test_linear_regression_training(self):
        """Test linear regression training."""
        model = LinearRegressionModel()
        model.train(self.X_train, self.y_train)
        self.assertTrue(model.is_trained)

    def test_linear_regression_prediction(self):
        """Test linear regression prediction."""
        model = LinearRegressionModel()
        model.train(self.X_train, self.y_train)
        predictions = model.predict(self.X_test)
        self.assertEqual(len(predictions), 5)

    def test_random_forest_training(self):
        """Test random forest training."""
        model = RandomForestModel()
        model.train(self.X_train, self.y_train)
        self.assertTrue(model.is_trained)

    def test_model_manager_create_model(self):
        """Test model manager creation."""
        mm = ModelManager()
        model = mm.create_model("linear_regression")
        self.assertIsNotNone(model)
        self.assertEqual(model.name, "LinearRegression")

    def test_model_manager_train_and_predict(self):
        """Test model manager training and prediction."""
        mm = ModelManager()
        mm.train_model("linear_regression", self.X_train, self.y_train)
        predictions = mm.predict("linear_regression", self.X_test)
        self.assertEqual(len(predictions), 5)


class TestModelEvaluator(unittest.TestCase):
    """Test ModelEvaluator class."""

    def setUp(self):
        """Create test predictions."""
        self.y_true = np.array([10, 20, 30, 40, 50])
        self.y_pred = np.array([12, 19, 31, 38, 52])

    def test_mse_calculation(self):
        """Test MSE calculation."""
        evaluator = ModelEvaluator()
        mse = evaluator.calculate_mse(self.y_true, self.y_pred)
        self.assertGreater(mse, 0)

    def test_rmse_calculation(self):
        """Test RMSE calculation."""
        evaluator = ModelEvaluator()
        rmse = evaluator.calculate_rmse(self.y_true, self.y_pred)
        self.assertGreater(rmse, 0)

    def test_r2_score_calculation(self):
        """Test R² score calculation."""
        evaluator = ModelEvaluator()
        r2 = evaluator.calculate_r2_score(self.y_true, self.y_pred)
        self.assertLess(r2, 1.0)
        self.assertGreater(r2, 0.0)

    def test_evaluation_metrics(self):
        """Test full evaluation."""
        evaluator = ModelEvaluator()
        metrics = evaluator.evaluate(self.y_true, self.y_pred)
        self.assertIn("mse", metrics)
        self.assertIn("rmse", metrics)
        self.assertIn("r2_score", metrics)


class TestIntegration(unittest.TestCase):
    """Integration tests for the full pipeline."""

    def setUp(self):
        """Create test dataset."""
        np.random.seed(42)
        self.data = pd.DataFrame({
            "feature1": np.random.randn(50),
            "feature2": np.random.randn(50),
            "feature3": np.random.randn(50),
            "price": np.random.randn(50) * 100 + 200,
        })

    def test_full_pipeline(self):
        """Test complete ML pipeline."""
        # Load data
        dm = DataManager(target_column="price")
        dm.data = self.data
        dm.validate_data()

        # Preprocess
        preprocessor = Preprocessor()
        X = dm.get_features_dataframe()
        y = dm.get_target()

        X_train, X_test, y_train, y_test = preprocessor.split_train_test(X, y, test_size=0.2)
        preprocessor.fit(X_train)
        X_train_processed = preprocessor.transform(X_train)
        X_test_processed = preprocessor.transform(X_test)

        # Feature engineering
        fe = FeatureEngineer()
        stats = fe.calculate_feature_statistics(X_train_processed)
        self.assertGreater(stats["n_numeric"], 0)

        # Model training
        mm = ModelManager()
        mm.train_model("linear_regression", X_train_processed.values, y_train)

        # Evaluation
        y_pred = mm.predict("linear_regression", X_test_processed.values)
        evaluator = ModelEvaluator()
        metrics = evaluator.evaluate(y_test, y_pred)

        self.assertIn("r2_score", metrics)
        self.assertGreater(metrics["r2_score"], -1)


# Test Suite
def suite():
    """Create test suite."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    suite.addTests(loader.loadTestsFromTestCase(TestDataManager))
    suite.addTests(loader.loadTestsFromTestCase(TestPreprocessor))
    suite.addTests(loader.loadTestsFromTestCase(TestFeatureEngineer))
    suite.addTests(loader.loadTestsFromTestCase(TestModelManager))
    suite.addTests(loader.loadTestsFromTestCase(TestModelEvaluator))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))

    return suite


if __name__ == "__main__":
    # Run with: python -m unittest tests.test_suite -v
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite())
