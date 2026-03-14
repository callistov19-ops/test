"""
Real Estate Price Prediction (REPP) System
==========================================
A comprehensive machine learning application for predicting property prices.

Project Structure:
    repp/
    ├── __init__.py
    ├── config.py           # Configuration
    ├── exceptions.py       # Custom Exceptions
    ├── data/
    │   ├── __init__.py
    │   └── manager.py      # Data Management
    ├── preprocessing/
    │   ├── __init__.py
    │   └── processor.py    # Data Preprocessing
    ├── features/
    │   ├── __init__.py
    │   └── engineer.py     # Feature Engineering
    ├── models/
    │   ├── __init__.py
    │   ├── base.py         # Base Model Class
    │   └── manager.py      # Model Management
    ├── evaluation/
    │   ├── __init__.py
    │   └── evaluator.py    # Model Evaluation
    ├── visualization/
    │   ├── __init__.py
    │   └── plotter.py      # Visualization
    ├── utils/
    │   ├── __init__.py
    │   └── helpers.py      # Utility Functions
    └── cli.py              # Command Line Interface

Testing:
    tests/
    ├── test_data_manager.py
    ├── test_preprocessor.py
    ├── test_models.py
    ├── test_evaluator.py
    └── test_integration.py

Root:
    ├── main.py             # Entry Point
    ├── requirements.txt
    ├── setup.py
    └── README.md
"""

import os
import sys

# Setup path
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)
