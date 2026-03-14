# DOKUMENTASI APLIKASI PREDIKSI HARGA PROPERTI
## Mata Kuliah: Perancangan Aplikasi Sains Data

---

## 1. DESKRIPSI APLIKASI

### Judul: Real Estate Price Prediction System (REPP)
Aplikasi ini adalah sistem prediksi harga properti yang menggunakan teknik Machine Learning untuk memprediksi harga rumah berdasarkan fitur-fitur karakteristik properti.

### Tujuan Aplikasi:
- Memprediksi harga properti dengan akurat menggunakan data historis
- Memberikan insight tentang faktor-faktor yang mempengaruhi harga properti
- Menyajikan analisis visualisasi data yang komprehensif
- Memudahkan stakeholder dalam pengambilan keputusan investasi properti

### Use Case:
- Realtor/Agen Properti: untuk estimasi harga jual properti
- Investor: untuk analisis ROI properti
- Pembeli: untuk mengetahui harga pasar yang kompetitif

---

## 2. ARSITEKTUR APLIKASI

### Diagram Komponen:
```
┌─────────────────────────────────────────────────────┐
│            USER INTERFACE / CLI                      │
├─────────────────────────────────────────────────────┤
│                                                       │
│  ┌──────────────┐  ┌──────────────┐  ┌───────────┐ │
│  │ Data Manager │  │ Model Manager│  │Visualizer │ │
│  └──────────────┘  └──────────────┘  └───────────┘ │
│                                                       │
├─────────────────────────────────────────────────────┤
│         BUSINESS LOGIC LAYER (OOP-based)            │
│  ┌────────────┐ ┌────────────┐ ┌────────────────┐  │
│  │  DataPrep  │ │   Models   │ │  Evaluator     │  │
│  │  Feature   │ │ (Regression)│ │  (Metrics)    │  │
│  │ Engineering│ │            │ │                │  │
│  └────────────┘ └────────────┘ └────────────────┘  │
│                                                       │
├─────────────────────────────────────────────────────┤
│         DATA LAYER                                   │
│  ┌─────────────────────────────────────────────────┤
│  │ CSV Dataset / Database Connection               │
│  └─────────────────────────────────────────────────┤
└─────────────────────────────────────────────────────┘
```

### Database Schema (jika menggunakan SQL):
```
tbl_properties:
  - property_id (PRIMARY KEY)
  - square_feet (FLOAT)
  - bedrooms (INT)
  - bathrooms (INT)
  - year_built (INT)
  - garage_cars (INT)
  - price (FLOAT)
  - address (VARCHAR)
  - created_at (TIMESTAMP)

tbl_predictions:
  - prediction_id (PRIMARY KEY)
  - property_id (FOREIGN KEY)
  - predicted_price (FLOAT)
  - confidence_score (FLOAT)
  - prediction_date (TIMESTAMP)
```

---

## 3. FUNGSI-FUNGSI MINIMAL YANG ADA

### A. Data Management Module
| Fungsi | Deskripsi |
|--------|-----------|
| `load_data()` | Memuat dataset dari file CSV |
| `validate_data()` | Validasi integritas dan format data |
| `get_data_statistics()` | Hitung statistik deskriptif |
| `check_missing_values()` | Deteksi dan lapor missing values |
| `export_data()` | Export data ke format lain |

### B. Data Preprocessing Module
| Fungsi | Deskripsi |
|--------|-----------|
| `handle_missing_values()` | Impute missing values dengan strategi tertentu |
| `detect_outliers()` | Deteksi outlier menggunakan IQR/Z-score |
| `normalize_features()` | Normalisasi fitur (StandardScaler/MinMaxScaler) |
| `encode_categorical()` | Encode variabel kategori |
| `split_train_test()` | Split data untuk training dan testing |

### C. Feature Engineering Module
| Fungsi | Deskripsi |
|--------|-----------|
| `create_polynomial_features()` | Buat fitur polinomial |
| `select_features()` | Seleksi fitur terpenting (correlation, importance) |
| `calculate_feature_importance()` | Hitung importance score |

### D. Model Management Module
| Fungsi | Deskripsi |
|--------|-----------|
| `train_linear_regression()` | Train model Linear Regression |
| `train_random_forest()` | Train model Random Forest |
| `train_gradient_boosting()` | Train model Gradient Boosting |
| `predict()` | Lakukan prediksi |
| `save_model()` | Simpan model ke file |
| `load_model()` | Load model dari file |

### E. Model Evaluation Module
| Fungsi | Deskripsi |
|--------|-----------|
| `calculate_mse()` | Hitung Mean Squared Error |
| `calculate_rmse()` | Hitung Root Mean Squared Error |
| `calculate_mae()` | Hitung Mean Absolute Error |
| `calculate_r2_score()` | Hitung R² Score |
| `generate_report()` | Generate laporan evaluasi |

### F. Visualization Module
| Fungsi | Deskripsi |
|--------|-----------|
| `plot_distribution()` | Plot distribusi fitur |
| `plot_correlation_matrix()` | Plot matrik korelasi |
| `plot_residuals()` | Plot residual analysis |
| `plot_feature_importance()` | Plot feature importance |
| `plot_predictions_vs_actual()` | Plot prediksi vs actual |

---

## 4. DOKUMENTASI OOP & FUNCTIONAL PROGRAMMING

### 4.1 OOP Approach (Primary)

#### Class Diagram:
```
┌─────────────────────────┐
│      DataManager        │
├─────────────────────────┤
│ - data: DataFrame       │
│ - file_path: str        │
├─────────────────────────┤
│ + load_data()           │
│ + validate_data()       │
│ + get_statistics()      │
└─────────────────────────┘
           △
           │ uses
           │
┌─────────────────────────┐
│     Preprocessor        │
├─────────────────────────┤
│ - scaler: Scaler        │
│ - imputer: Imputer      │
├─────────────────────────┤
│ + handle_missing()      │
│ + normalize_features()  │
│ + encode_categorical()  │
└─────────────────────────┘
           △
           │ uses
           │
┌─────────────────────────┐        ┌──────────────────┐
│    ModelManager         │◄───────│  BaseModel       │
├─────────────────────────┤        ├──────────────────┤
│ - model: Model          │        │ - model: any     │
│ - model_type: str       │        │ - name: str      │
├─────────────────────────┤        ├──────────────────┤
│ + train()               │        │ + train()        │
│ + predict()             │        │ + predict()      │
│ + save_model()          │        │ + evaluate()     │
│ + load_model()          │        └──────────────────┘
└─────────────────────────┘
           △
           │
    ┌──────┴──────┬──────────────┐
    │             │              │
┌───────┐  ┌────────────┐  ┌──────────────┐
│Linear │  │RandomForest│  │Gradient      │
│Regr.  │  │Regression  │  │Boosting      │
└───────┘  └────────────┘  └──────────────┘
```

### 4.2 Functional Programming Approach (Complementary)

Menggunakan functional paradigm untuk:
- Pure functions untuk transformasi data
- Higher-order functions untuk pipeline
- Function composition untuk operasi kompleks
- Immutability di level tertentu

---

## 5. ERROR HANDLING & ROBUSTNESS

### 5.1 Custom Exceptions
```python
class DataScienceException(Exception):
    """Base exception for data science operations"""
    pass

class DataLoadError(DataScienceException):
    """Raised when data loading fails"""
    pass

class DataValidationError(DataScienceException):
    """Raised when data validation fails"""
    pass

class ModelTrainingError(DataScienceException):
    """Raised when model training fails"""
    pass

class PredictionError(DataScienceException):
    """Raised when prediction fails"""
    pass
```

### 5.2 Error Handling Strategy

| Layer | Error Type | Handling Strategy |
|-------|-----------|------------------|
| Data Loading | File not found, corrupt data | Try-except dengan logging, user feedback |
| Data Validation | Missing values, invalid types | Exception raising dengan detail message |
| Preprocessing | Scale/encode errors | Fallback ke default strategy, log warning |
| Model Training | Insufficient data, convergence | Retry dengan parameter berbeda, validation |
| Prediction | Invalid input, model not loaded | Input validation, clear error messages |

### 5.3 Input Validation
```python
def validate_input(data: dict) -> bool:
    • Check tipe data
    • Range validation
    • Missing values check
    • Type conversion jika perlu
    • Raise exception jika invalid
```

### 5.4 Logging Strategy
- INFO: Data loaded, model trained, predictions made
- WARNING: Data quality issues, convergence warnings
- ERROR: Failures, exceptions
- DEBUG: Detailed execution flow

---

## 6. TEKNIK PENGUJIAN (Testing Techniques)

### 6.1 Unit Testing
- Test setiap fungsi individual
- Mock eksternal dependencies
- Test edge cases dan error conditions

**Contoh:**
```python
def test_data_loading_success(self):
    """Test loading valid data"""

def test_data_loading_file_not_found(self):
    """Test loading non-existent file"""

def test_normalize_features_range(self):
    """Test normalized values in [0,1]"""
```

### 6.2 Integration Testing
- Test interaksi antar modules
- Test end-to-end workflow
- Test data flow

**Contoh:**
```python
def test_full_pipeline(self):
    """Test data loading → preprocessing → training → prediction"""
```

### 6.3 Test Categories

| Kategori | Fokus | Tools |
|----------|-------|-------|
| **Unit Tests** | Individual functions | pytest, unittest |
| **Integration Tests** | Module interaction | pytest |
| **Performance Tests** | Speed, memory | memory_profiler, timeit |
| **Data Quality Tests** | Data integrity | pandas validation |
| **Model Tests** | Model accuracy, stability | sklearn metrics |

### 6.4 Coverage Requirements
- Minimum code coverage: 80%
- Critical functions: 100%
- Error handling: 100%

### 6.5 Validation Data Tests
```python
def test_model_accuracy_threshold():
    """Model R² score harus > 0.7"""

def test_prediction_range():
    """Predicted price harus reasonable range"""

def test_feature_importance():
    """Feature importance scores valid"""
```

---

## 7. CRITERIA PEMENUHAN PROGRAM YANG BAIK

### 7.1 SIMPLICITY (Kesederhanaan)
- ✅ Interface yang jelas dan intuitif
- ✅ Fungsi-fungsi memiliki single responsibility
- ✅ Menghindari nested logic yang kompleks
- ✅ Dependencies minimal

### 7.2 MODULARITY (Modularitas)
- ✅ Kode terorganisir dalam modules terpisah
- ✅ Loose coupling antar modules
- ✅ High cohesion dalam module
- ✅ Easy to extend dengan fitur baru

### 7.3 READABILITY (Keterbacaan)
- ✅ Naming convention yang konsisten
- ✅ Docstring dan comments yang jelas
- ✅ Type hints untuk clarity
- ✅ Formatting mengikuti PEP 8

### 7.4 PERFORMANCE (Performa)
- ✅ Optimized data processing
- ✅ Vectorized operations dengan NumPy
- ✅ Caching untuk repeated computations
- ✅ Efficient model training

### 7.5 ROBUSTNESS (Ketangguhan)
- ✅ Comprehensive error handling
- ✅ Input validation
- ✅ Logging untuk debugging
- ✅ Unit tests dengan good coverage
- ✅ Graceful degradation

---

## 8. TEKNOLOGI & LIBRARIES YANG DIGUNAKAN

```
Python 3.9+

Data Processing:
- pandas: Data manipulation
- numpy: Numerical computing

Machine Learning:
- scikit-learn: ML algorithms
- xgboost / lightgbm: Gradient boosting

Visualization:
- matplotlib/seaborn: Statistical plots

Testing:
- pytest: Testing framework
- unittest: Standard testing

Utilities:
- python-dotenv: Configuration
- joblib: Model serialization
- logging: Application logging
```

---

## 9. INSTALASI & RUNNING

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run application
python main.py

# 4. Run tests
pytest tests/ -v --cov

# 5. Run specific module
python -m repp.cli
```

---

