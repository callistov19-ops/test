"""
Main Application - Real Estate Price Prediction
===============================================
Demonstrates the complete ML pipeline with all modules.

Usage:
    python main.py [--create-sample] [--data FILE] [--debug]
"""

import logging
import sys
import argparse
import numpy as np
import pandas as pd
from pathlib import Path
from typing import Tuple
import warnings

warnings.filterwarnings("ignore")

# Import application modules
from config import config
from data_manager import DataManager
from preprocessor import Preprocessor
from feature_engineer import FeatureEngineer
from model_manager import ModelManager
from evaluator import ModelEvaluator
from exceptions import DataScienceException

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class REPPApplication:
    """
    Real Estate Price Prediction Application.

    Complete pipeline for ML model training and prediction.
    """

    def __init__(self):
        """Initialize application."""
        logger.info("=" * 70)
        logger.info("Initializing REPP Application (Real Estate Price Prediction)")
        logger.info("=" * 70)
        self.data_manager = DataManager(target_column="price")
        self.preprocessor = None
        self.feature_engineer = FeatureEngineer()
        self.model_manager = ModelManager()
        self.evaluator = ModelEvaluator()

    def load_and_validate_data(self, data_path: str) -> bool:
        """Load and validate data."""
        try:
            logger.info(f"\n📊 STEP 1: Loading data from {data_path}")
            data = self.data_manager.load_data(data_path)

            logger.info("✓ Data loading successful")
            logger.info("Validating data...")
            validation_results = self.data_manager.validate_data()

            logger.info(f"✓ Data validation passed")
            logger.info(f"  - Rows: {validation_results['rows']}")
            logger.info(f"  - Columns: {validation_results['columns']}")
            logger.info(f"  - Duplicates: {validation_results['duplicates']}")

            stats = self.data_manager.get_statistics()
            logger.info(f"  - Numeric columns: {len(stats['numeric_columns'])}")

            missing = self.data_manager.check_missing_values()
            if len(missing) > 0:
                logger.warning(f"  - Found {len(missing)} columns with missing values")
                for _, row in missing.iterrows():
                    logger.warning(f"    {row['Column']}: {row['Missing_Percentage']:.1f}% missing")

            return True

        except DataScienceException as e:
            logger.error(f"✗ Data validation failed: {e}")
            return False

    def preprocess_data(self) -> Tuple[pd.DataFrame, pd.DataFrame, np.ndarray, np.ndarray]:
        """Preprocess data."""
        try:
            logger.info(f"\n🔧 STEP 2: Preprocessing data")

            X = self.data_manager.get_features_dataframe()
            y = self.data_manager.get_target()
            logger.info(f"  Initial data shape: {X.shape}")

            # Remove duplicates
            logger.info("  - Removing duplicates...")
            X_dedup = self.preprocessor.remove_duplicates(X)
            removed_dups = len(X) - len(X_dedup)
            if removed_dups > 0:
                logger.info(f"    ✓ Removed {removed_dups} duplicate rows")

            # Handle missing values
            logger.info("  - Handling missing values (strategy: mean)...")
            X_filled = self.preprocessor.handle_missing_values(X_dedup, strategy="mean")
            logger.info(f"    ✓ Missing values handled")

            # Split train-test
            logger.info("  - Splitting train-test data (80-20)...")
            X_train, X_test, y_train, y_test = self.preprocessor.split_train_test(
                X_filled, y, test_size=0.2, random_state=42
            )
            logger.info(f"    ✓ Train set: {X_train.shape}")
            logger.info(f"    ✓ Test set: {X_test.shape}")

            # Fit scaler
            logger.info("  - Fitting scaler (StandardScaler)...")
            self.preprocessor.fit(X_train)
            X_train_processed = self.preprocessor.transform(X_train)
            X_test_processed = self.preprocessor.transform(X_test)
            logger.info(f"    ✓ Data normalized (scaled)")

            logger.info(f"✓ Preprocessing completed")
            return X_train_processed, X_test_processed, y_train, y_test

        except DataScienceException as e:
            logger.error(f"✗ Preprocessing failed: {e}")
            raise

    def train_models(self, X_train: np.ndarray, y_train: np.ndarray) -> dict:
        """Train multiple models."""
        try:
            logger.info(f"\n🤖 STEP 3: Training models")
            models = {}

            for i, model_type in enumerate(config.model_config.models, 1):
                logger.info(f"  {i}. Training {model_type}...")
                model = self.model_manager.train_model(model_type, X_train, y_train)
                models[model_type] = model
                logger.info(f"     ✓ {model_type} trained")

            logger.info(f"✓ Model training completed ({len(models)} models)")
            return models

        except DataScienceException as e:
            logger.error(f"✗ Model training failed: {e}")
            raise

    def evaluate_models(self, models: dict, X_test: np.ndarray, y_test: np.ndarray) -> pd.DataFrame:
        """Evaluate trained models."""
        try:
            logger.info(f"\n📈 STEP 4: Evaluating models")
            predictions = {}

            for model_type, model in models.items():
                logger.info(f"  - Predicting with {model_type}...")
                y_pred = model.predict(X_test)
                predictions[model_type] = y_pred

            logger.info(f"  - Comparing models...")
            results = self.evaluator.compare_models(predictions, y_test)

            logger.info(f"✓ Evaluation completed\n")
            logger.info("=" * 70)
            logger.info("MODEL EVALUATION RESULTS:")
            logger.info("=" * 70)
            logger.info(results.to_string(index=False))
            logger.info("=" * 70)

            # Get best model
            best_model, best_r2 = self.evaluator.get_best_metric_model(results, metric="r2_score")
            logger.info(f"\n🏆 BEST MODEL: {best_model} (R² = {best_r2:.4f})")
            logger.info("=" * 70)

            return results

        except DataScienceException as e:
            logger.error(f"✗ Model evaluation failed: {e}")
            raise

    def save_results(self, results: pd.DataFrame, output_path: str = "results.csv") -> None:
        """Save evaluation results to CSV."""
        try:
            output_file = config.output_dir / output_path
            results.to_csv(output_file, index=False)
            logger.info(f"\n💾 Results saved to: {output_file}")
        except Exception as e:
            logger.error(f"✗ Failed to save results: {e}")

    def run_full_pipeline(self, data_path: str) -> None:
        """Run complete ML pipeline."""
        try:
            logger.info("\n" + "=" * 70)
            logger.info("STARTING REPP FULL PIPELINE")
            logger.info("=" * 70)

            # Step 1: Load and validate
            if not self.load_and_validate_data(data_path):
                logger.error("✗ Data loading failed - exiting")
                return

            # Step 2: Initialize preprocessor
            self.preprocessor = Preprocessor(scaler_type="standard")

            # Step 3: Preprocess
            X_train, X_test, y_train, y_test = self.preprocess_data()

            # Step 4: Train models
            models = self.train_models(X_train, y_train)

            # Step 5: Evaluate models
            results = self.evaluate_models(models, X_test, y_test)

            # Step 6: Save results
            self.save_results(results)

            logger.info("\n" + "=" * 70)
            logger.info("✅ REPP PIPELINE COMPLETED SUCCESSFULLY!")
            logger.info("=" * 70 + "\n")

        except Exception as e:
            logger.error(f"\n✗ Pipeline failed: {e}")
            logger.error("=" * 70)
            sys.exit(1)


def create_sample_data():
    """Create sample real estate dataset."""
    np.random.seed(42)
    n_samples = 100

    # Generate realistic data
    square_feet = np.random.randint(1000, 5000, n_samples)
    bedrooms = np.random.randint(1, 6, n_samples)
    bathrooms = np.random.randint(1, 4, n_samples)
    year_built = np.random.randint(1980, 2023, n_samples)
    garage_cars = np.random.randint(0, 4, n_samples)

    # Create correlated price (realistic relationships)
    price = (
        square_feet * 50 +
        bedrooms * 30000 +
        bathrooms * 40000 +
        (2023 - year_built) * (-500) +
        garage_cars * 15000 +
        np.random.normal(0, 50000, n_samples)
    )

    data = pd.DataFrame({
        "square_feet": square_feet,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "year_built": year_built,
        "garage_cars": garage_cars,
        "price": price,
    })

    sample_path = config.data_dir / "sample_properties.csv"
    data.to_csv(sample_path, index=False)
    logger.info(f"\n✅ Sample data created: {sample_path}")
    logger.info(f"   - 100 property samples generated")
    logger.info(f"   - Realistic price correlations included\n")

    return sample_path


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Real Estate Price Prediction System (REPP)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --create-sample          # Run with auto-generated sample data
  python main.py --data data/my_data.csv  # Run with your custom data
  python main.py --create-sample --debug  # Run with debug logging
        """
    )
    parser.add_argument("--data", type=str, default=None, help="Path to data CSV file")
    parser.add_argument("--create-sample", action="store_true", help="Create and use sample data")
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")

    args = parser.parse_args()

    # Set debug mode
    if args.debug:
        logging.getLogger().setLevel(logging.DEBUG)
        config.debug = True
        logger.debug("Debug mode enabled")

    # Initialize application
    app = REPPApplication()

    # Determine data source and run pipeline
    if args.create_sample:
        logger.info("\n🆕 Creating sample data...")
        data_path = create_sample_data()
        app.run_full_pipeline(str(data_path))
    elif args.data:
        logger.info(f"\n📁 Using provided data: {args.data}")
        app.run_full_pipeline(args.data)
    else:
        # Check if default sample exists
        default_sample = config.data_dir / "sample_properties.csv"
        if default_sample.exists():
            logger.info(f"\n📁 Using existing sample data: {default_sample}")
            app.run_full_pipeline(str(default_sample))
        else:
            logger.info("⚠️  No data provided. Creating sample data...")
            data_path = create_sample_data()
            app.run_full_pipeline(str(data_path))


if __name__ == "__main__":
    main()
