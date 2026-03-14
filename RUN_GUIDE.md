# 🚀 PANDUAN LENGKAP MENJALANKAN APLIKASI REPP

## 📍 Lokasi File

**main.py** ada di:
```
c:\Users\ahnaf ariacheda\Documents\Project Jawir\main.py
```

Bersama dengan 7 modul lainnya:
```
Project Jawir/
├── main.py                 ⭐ FILE UTAMA (application orchestrator)
├── config.py              (konfigurasi)
├── exceptions.py          (error handling)
├── data_manager.py        (data loading)
├── preprocessor.py        (preprocessing)
├── feature_engineer.py    (feature engineering)
├── model_manager.py       (model training)
├── evaluator.py           (evaluation)
├── test_suite.py          (testing)
└── requirements.txt       (dependencies)
```

---

## ⚡ QUICK START (3 MENIT)

### **Metode #1: Command Prompt / Terminal (RECOMMENDED)**

**Step 1: Buka Command Prompt/PowerShell**
```
Tekan: Windows + R
Ketik: cmd
Tekan: Enter
```

**Step 2: Navigate ke project folder**
```bash
cd "c:\Users\ahnaf ariacheda\Documents\Project Jawir"
```

**Step 3: Setup Python Environment**
```bash
# Buat virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

**Output yang diharapkan:**
```
Successfully installed pandas-2.0.3 numpy-1.24.3 scikit-learn-1.3.0 ...
```

**Step 4: Jalankan Aplikasi**
```bash
# CARA TERMUDAH - dengan sample data otomatis
python main.py --create-sample
```

---

## 🎯 CARA MENJALANKAN (3 PILIHAN)

### **PILIHAN 1: Jalankan dengan Sample Data Otomatis** ⭐ PALING MUDAH
```bash
python main.py --create-sample
```
**Hasil:**
- 100 sample data properti otomatis dibuat
- Model dilatih
- Hasil evaluation ditampilkan
- CSV hasil tersimpan

**Output Example:**
```
======================================================================
STARTING REPP FULL PIPELINE
======================================================================

📊 STEP 1: Loading data
✓ Data loading successful
✓ Data validation passed
  - Rows: 100
  - Columns: 6

🔧 STEP 2: Preprocessing data
  ✓ Removed 0 duplicate rows
  ✓ Missing values handled
  ✓ Train set: (80, 6), Test set: (20, 6)
  ✓ Data normalized (scaled)

🤖 STEP 3: Training models
  1. Training linear_regression...
  2. Training random_forest...
  ✓ Model training completed (2 models)

📈 STEP 4: Evaluating models
======================================================================
MODEL EVALUATION RESULTS:
======================================================================
                 model         rmse          mae    r2_score      mape
   linear_regression    25000.50    18000.30        0.9234    0.1534
      random_forest     22000.75    15000.20        0.9512    0.1245
======================================================================

🏆 BEST MODEL: random_forest (R² = 0.9512)
======================================================================

💾 Results saved to: output/results.csv

✅ REPP PIPELINE COMPLETED SUCCESSFULLY!
```

---

### **PILIHAN 2: Jalankan dengan Data Sendiri**

**Pertama, siapkan CSV file Anda dengan kolom:**
```
square_feet, bedrooms, bathrooms, year_built, garage_cars, price
1500,        3,        2,         2010,       2,           250000
2000,        4,        3,         2015,       2,           350000
...
```

**Kemudian jalankan:**
```bash
python main.py --data c:\Users\ahnaf ariacheda\Documents\Project Jawir\data\your_data.csv
```

Atau:
```bash
python main.py --data data/your_data.csv
```

---

### **PILIHAN 3: Dengan Debug Mode (untuk development)**

Jika ingin melihat semua detail logging:
```bash
python main.py --create-sample --debug
```

Akan menampilkan DEBUG level logs dengan informasi detail.

---

## 📊 OUTPUT YANG DIHASILKAN

### **1. Console Output**
Tampilan di command prompt dengan:
- Loading status ✓
- Preprocessing steps ✓
- Model training progress ✓
- Evaluation metrics ✓
- Best model recommendation ✓

### **2. CSV File**
File `output/results.csv`:
```csv
model,rmse,mae,r2_score,mape
linear_regression,25000.50,18000.30,0.9234,0.1534
random_forest,22000.75,15000.20,0.9512,0.1245
```

### **3. Log File** (dalam console)
```
2024-03-14 10:30:45 - __main__ - INFO - Loading data
2024-03-14 10:30:46 - preprocessor - INFO - Preprocessing data
2024-03-14 10:30:48 - model_manager - INFO - Training models
2024-03-14 10:30:50 - evaluator - INFO - Evaluation completed
```

---

## 🧪 MENJALANKAN TESTS

### **Run Semua Tests**
```bash
python -m pytest test_suite.py -v
```

**Output:**
```
test_suite.py::TestDataManager::test_data_loading PASSED
test_suite.py::TestDataManager::test_data_validation PASSED
test_suite.py::TestPreprocessor::test_fit_transform PASSED
...
================== 20 passed in 5.23s ==================
```

### **Run dengan Coverage Report**
```bash
python -m pytest test_suite.py -v --cov --cov-report=html
```

Akan generate HTML report di `htmlcov/index.html`

### **Run Specific Test**
```bash
python -m pytest test_suite.py::TestDataManager -v
```

---

## 🔍 TROUBLESHOOTING

### ❌ Error: "ModuleNotFoundError: No module named 'pandas'"
**Solusi:**
```bash
pip install -r requirements.txt
```

### ❌ Error: "No such file or directory"
**Solusi:** Pastikan Anda sudah `cd` ke folder Project Jawir
```bash
cd "c:\Users\ahnaf ariacheda\Documents\Project Jawir"
```

### ❌ Error: "Python command not found"
**Solusi:** Python belum di-install atau belum di-PATH
- Install Python dari python.org
- Saat install, check "Add Python to PATH"

### ❌ Error: "Permission denied"
**Solusi:** Jalankan command prompt sebagai Administrator

### ❌ Virtual environment tidak activate
**Solusi:** Pastikan Anda melihat `(venv)` di awal command prompt
```
(venv) C:\Users\ahnaf ariacheda\Documents\Project Jawir>
```

---

## 📋 COMPLETE WORKFLOW CHECKLIST

- [ ] **Setup** - Install Python 3.9+
- [ ] **Navigate** - `cd "c:\Users\ahnaf ariacheda\Documents\Project Jawir"`
- [ ] **Create venv** - `python -m venv venv`
- [ ] **Activate venv** - `venv\Scripts\activate`
- [ ] **Install deps** - `pip install -r requirements.txt`
- [ ] **Run app** - `python main.py --create-sample`
- [ ] **Check output** - Lihat hasil di console dan `output/results.csv`
- [ ] **Run tests** - `pytest test_suite.py -v`
- [ ] **All pass!** ✅

---

## 📁 FOLDER STRUCTURE YANG DIBUAT OTOMATIS

Setelah menjalankan aplikasi, struktur folder akan menjadi:
```
Project Jawir/
├── main.py
├── config.py
├── ... (semua .py files)
├── requirements.txt
│
├── data/                          ← AUTO CREATED
│   └── sample_properties.csv      ← AUTO CREATED (jika --create-sample)
│
└── output/                        ← AUTO CREATED
    └── results.csv               ← AUTO CREATED (hasil evaluation)
```

---

## 🎓 UNTUK PRESENTASI

### **Demo Flow:**

1. **Setup (1 menit)**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Run Aplikasi (2 menit)**
   ```bash
   python main.py --create-sample
   ```

3. **Show Results (1 menit)**
   - Tunjukkan console output
   - Buka `output/results.csv`
   - Jelaskan model terbaik

4. **Run Tests (2 menit)**
   ```bash
   pytest test_suite.py -v
   ```

---

## 💡 TIPS PENTING

### ✅ JANGAN LUPA:
- Always activate venv sebelum run aplikasi
- Install requirements dari file `requirements.txt`
- Data CSV harus punya kolom: `square_feet, bedrooms, bathrooms, year_built, garage_cars, price`

### ✅ TIPS:
- Gunakan sample data terlebih dahulu untuk testing
- Lihat `PROJECT_DOCUMENTATION.md` untuk detail teknis
- Lihat `test_suite.py` untuk contoh penggunaan setiap module
- Lihat docstring di setiap file untuk penjelasan detail

### ✅ COMMON COMMANDS:
```bash
# Setup awal
python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt

# Jalankan aplikasi
python main.py --create-sample

# Jalankan tests
pytest test_suite.py -v

# Debug mode
python main.py --create-sample --debug

# Dengan data custom
python main.py --data data/my_data.csv
```

---

## 📞 CONTACT & SUPPORT

Jika ada error atau pertanyaan:
1. Baca file dokumentasi yang relevan
2. Cek error message di console output
3. Lihat `test_suite.py` untuk contoh penggunaan
4. Cek `PROJECT_DOCUMENTATION.md` untuk detail teknis

---

## ✨ SELESAI!

Aplikasi REPP siap digunakan! 🎉

**Mulai dari sini:**
```bash
python main.py --create-sample
```

Enjoy! 🚀
