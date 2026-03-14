# README: Real Estate Price Prediction (REPP) System

## 📋 Daftar Isi
1. [Deskripsi Aplikasi](#deskripsi-aplikasi)2. [Kriteria Program Baik](#kriteria-program-baik)
3. [Instalasi & Setup](#instalasi--setup)
4. [Penggunaan](#penggunaan)
5. [Struktur Proyek](#struktur-proyek)
6. [Testing](#testing)
7. [Dokumentasi API](#dokumentasi-api)

---

## 📝 Deskripsi Aplikasi

**REPP (Real Estate Price Prediction)** adalah sistem pembelajaran mesin komprehensif untuk memprediksi harga properti. Aplikasi menggunakan data historis properti untuk membuat prediksi harga yang akurat.

### Target Pengguna:
- **Agen Properti**: Estimasi harga jual properti
- **Investor**: Analisis ROI properti
- **Pembeli**: Mengetahui harga pasar kompetitif

### Dataset Input:
- Square footage (luas properti)
- Jumlah kamar tidur
- Jumlah kamar mandi
- Tahun dibangun
- Kapasitas garasi
- **Target**: Harga properti

---

## ✅ Kriteria Program Baik

Aplikasi ini memenuhi 5 kriteria program yang baik:

### 1. **SIMPLICITY (Kesederhanaan)**
- ✓ Interface CLI yang intuitif
- ✓ Fungsi-fungsi memiliki tanggung jawab tunggal
- ✓ Menghindari nested logic yang kompleks
- ✓ Dependencies minimal

**Contoh:**
```python
# Simple function - single responsibility
def load_data(file_path: str) -> pd.DataFrame:
    """Load CSV data - just loads, doesn't process"""
    return pd.read_csv(file_path)
```

### 2. **MODULARITY (Modularitas)**
- ✓ Terorganisir dalam 6 modul utama:
  - `data_manager.py` - Manajemen data
  - `preprocessor.py` - Preprocessing
  - `feature_engineer.py` - Feature engineering
  - `model_manager.py` - Model training
  - `evaluator.py` - Evaluasi model
  - `config.py` - Konfigurasi

**Module Interactions:**
```
main.py (Orkestrasi)
  ├─→ data_manager.py (Load & validate)
  ├─→ preprocessor.py (Transform data)
  ├─→ feature_engineer.py (Extract features)
  ├─→ model_manager.py (Train models)
  └─→ evaluator.py (Evaluate results)
```

### 3. **READABILITY (Keterbacaan)**
- ✓ Naming convention konsisten (snake_case)
- ✓ Docstrings lengkap untuk setiap class dan method
- ✓ Type hints di semua function signatures
- ✓ Commented untuk logika non-trivial

**Contoh:**
```python
def split_train_test(
    self,
    X: pd.DataFrame,
    y: np.ndarray,
    test_size: float = 0.2,
    random_state: int = 42
) -> Tuple[pd.DataFrame, pd.DataFrame, np.ndarray, np.ndarray]:
    """
    Split data into training and testing sets.

    Args:
        X: Features
        y: Target
        test_size: Proportion of test set (0.2 = 20%)
        random_state: Random seed for reproducibility

    Returns:
        Tuple of (X_train, X_test, y_train, y_test)
    """
```

### 4. **PERFORMANCE (Performa)**
- ✓ Vectorized operations menggunakan NumPy/Pandas
- ✓ Efficient model training dengan scikit-learn
- ✓ Batch processing untuk large datasets
- ✓ Optimal hyperparameters untuk models

**Optimizations:**
```python
# ❌ Slow - loops
for index, row in df.iterrows():
    result = row['value'] * 2

# ✅ Fast - vectorized
df['value'] = df['value'] * 2
```

### 5. **ROBUSTNESS (Ketangguhan)**
- ✓ Custom exception classes untuk error handling
- ✓ Input validation di setiap entry point
- ✓ Comprehensive logging
- ✓ Unit tests dengan 10+ test cases
- ✓ Graceful error recovery

**Exception Hierarchy:**
```python
DataScienceException (Base)
├── DataLoadError
├── DataValidationError
├── PreprocessingError
├── ModelTrainingError
├── PredictionError
├── FeatureEngineeringError
└── EvaluationError
```

---

## 🚀 Instalasi & Setup

### Requirements:
- Python 3.9+
- pip atau conda

### Step 1: Clone/Download Project
```bash
cd "c:\Users\ahnaf ariacheda\Documents\Project Jawir"
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Verify Installation
```bash
python main.py --help
```

---

## 💻 Penggunaan

### Quick Start: Run dengan Sample Data
```bash
python main.py --create-sample
```

### Run dengan Custom Data
```bash
python main.py --data data/your_data.csv
```

### Debug Mode
```bash
python main.py --create-sample --debug
```

### Expected Output:
```
2024-03-14 10:30:45 - __main__ - INFO - Initializing REPP Application
2024-03-14 10:30:45 - __main__ - INFO - Loading data from sample_properties.csv
2024-03-14 10:30:45 - data_manager - INFO - Successfully loaded data
...
2024-03-14 10:30:50 - __main__ - INFO - REPP pipeline completed successfully
```

---

## 📁 Struktur Proyek

```
Project Jawir/
│
├── config.py                      # Aplikasi konfigurasi
├── exceptions.py                  # Custom exceptions
├── data_manager.py                # Load & validate data
├── preprocessor.py                # Transform & normalize
├── feature_engineer.py            # Feature selection & engineering
├── model_manager.py               # Model training (OOP-based)
├── evaluator.py                   # Model evaluation
│
├── main.py                        # Entry point aplikasi
├── test_suite.py                  # Unit & integration tests
│
├── data/                          # Store datasets
│   └── sample_properties.csv
├── output/                        # Output results
│   └── results.csv
│
├── requirements.txt               # Python dependencies
├── README.md                      # Dokumentasi ini
└── PROJECT_DOCUMENTATION.md       # Dokumentasi lengkap
```

---

## 🧪 Testing

### Run All Tests
```bash
python -m pytest test_suite.py -v
```

### Run Specific Test Class
```bash
python -m pytest test_suite.py::TestDataManager -v
```

### Run with Coverage Report
```bash
python -m pytest test_suite.py -v --cov --cov-report=html
```

### Test Coverage:
- **Unit Tests**: 10+ test cases
- **Integration Tests**: 2+ test cases
- **Error Handling Tests**: Comprehensive exception testing
- **Data Quality Tests**: Validation & integrity tests

### Test Categories:

| Test | Purpose | Coverage |
|------|---------|----------|
| `TestDataManager` | Data loading & validation | 5 tests |
| `TestPreprocessor` | Data preprocessing | 4 tests |
| `TestFeatureEngineer` | Feature engineering | 3 tests |
| `TestModelManager` | Model training & prediction | 5 tests |
| `TestModelEvaluator` | Model evaluation metrics | 4 tests |
| `TestIntegration` | Full pipeline | 1 test |

---

## 📚 Dokumentasi API

### DataManager
```python
from data_manager import DataManager

dm = DataManager(target_column="price")
data = dm.load_data("data/properties.csv")
stats = dm.get_statistics()
```

### Preprocessor
```python
from preprocessor import Preprocessor

pp = Preprocessor(scaler_type="standard")
X_train, X_test, y_train, y_test = pp.split_train_test(X, y)
pp.fit(X_train)
X_train_scaled = pp.transform(X_train)
```

### FeatureEngineer
```python
from feature_engineer import FeatureEngineer

fe = FeatureEngineer()
selected_features = fe.select_features_by_correlation(X, y, n_features=10)
report = fe.get_feature_report(X, y)
```

### ModelManager
```python
from model_manager import ModelManager

mm = ModelManager()
model = mm.create_model("random_forest")
mm.train_model("random_forest", X_train, y_train)
predictions = mm.predict("random_forest", X_test)
```

### ModelEvaluator
```python
from evaluator import ModelEvaluator

evaluator = ModelEvaluator()
metrics = evaluator.evaluate(y_true, y_pred)
rmse = evaluator.calculate_rmse(y_true, y_pred)
```

---

## 🎯 Output Aplikasi

### Hasil Prediksi:
1. **Evaluation Report** (`output/results.csv`):
   - Model performance metrics
   - RMSE, MAE, R² Score
   - Model comparison

2. **Log File**:
   - Data loading status
   - Preprocessing steps
   - Model training progress
   - Evaluation results

### Contoh Evaluation Report:
```
model                  rmse      mae        r2_score   mape
linear_regression      25000.50  18000.30   0.92       0.15
random_forest         22000.75  15000.20   0.95       0.12
gradient_boosting     20000.25  14000.10   0.96       0.11
```

---

## 🔍 Analisis Error Handling

### Error Handling Strategy:

| Kondisi | Error Type | Handling |
|---------|-----------|----------|
| File tidak ditemukan | `DataLoadError` | Raise dengan path detail |
| Data invalid | `DataValidationError` | Validate dan report |
| Preprocessing gagal | `PreprocessingError` | Retry atau fallback |
| Training gagal | `ModelTrainingError` | Log dan raise |
| Prediction gagal | `PredictionError` | Input validation + error |

### Input Validation:
```python
def validate_input(data: dict) -> bool:
    # Check tipe data
    # Validasi range
    # Cek missing values
    # Exception jika invalid
```

---

## 📊 Pengujian & Validasi

### Teknik Testing:

1. **Unit Testing**
   - Individual function testing
   - Mock dependencies
   - Edge case coverage

2. **Integration Testing**
   - End-to-end pipeline
   - Module interactions
   - Data flow validation

3. **Performance Testing**
   - Memory usage
   - Execution time
   - Scalability

4. **Data Quality Testing**
   - Data integrity
   - Missing value handling
   - Outlier detection

---

## 📞 Troubleshooting

### Issue: "Module not found"
```bash
pip install -r requirements.txt
```

### Issue: "Data loading failed"
- Verify CSV format
- Check file path
- Ensure columns exist

### Issue: "Model training error"
- Check data shape
- Verify target column
- Ensure sufficient data (min. 2 samples)

---

## 📄 Lisensi & Notes

- Aplikasi untuk keperluan akademik (Mata Kuliah: Perancangan Aplikasi Sains Data)
- Menggunakan open-source libraries
- Python 3.9+ required

---

**Last Updated**: 14 Maret 2024
**Author**: Generated with Claude AI
**Status**: Ready for Production
