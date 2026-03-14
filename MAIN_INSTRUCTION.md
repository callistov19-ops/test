# 📦 FILE LOCATION & RUN INSTRUCTION

## ✅ DI MANA SEMUA FILE?

Semua file ada di **satu folder** (Project Jawir):
```
C:\Users\ahnaf ariacheda\Documents\Project Jawir\
```

---

## 📋 DAFTAR LENGKAP SEMUA FILE

### **CORE APPLICATION MODULES (8 files)**
```
✅ main.py                    ← APLIKASI UTAMA (jalankan file ini!)
✅ config.py                  ← Konfigurasi
✅ exceptions.py              ← Exception handling
✅ data_manager.py            ← Data loading
✅ preprocessor.py            ← Preprocessing
✅ feature_engineer.py        ← Feature engineering
✅ model_manager.py           ← Model training
✅ evaluator.py               ← Model evaluation
```

### **DOCUMENTATION (5 files)**
```
✅ RUN_GUIDE.md              ← 👈 BACA INI UNTUK MENJALANKAN APLIKASI
✅ QUICKSTART.md             ← Quick start (3 menit)
✅ README.md                 ← Overview lengkap
✅ PROJECT_DOCUMENTATION.md  ← Dokumentasi teknis detail
✅ SUMMARY.md                ← Requirements checklist
```

### **TESTING & CONFIGURATION (2 files)**
```
✅ test_suite.py             ← 20+ unit/integration tests
✅ requirements.txt          ← Python dependencies
```

### **AUTO-GENERATED (setelah run aplikasi)**
```
📁 data/
   └── sample_properties.csv (generated otomatis dengan --create-sample)

📁 output/
   └── results.csv (hasil evaluation)
```

---

## 🚀 CARA MENJALANKAN - 5 LANGKAH MUDAH

### **LANGKAH 1: Buka Command Prompt**
```
Windows + R → ketik: cmd → Enter
```

### **LANGKAH 2: Navigate ke Folder Project**
```bash
cd "c:\Users\ahnaf ariacheda\Documents\Project Jawir"
```

### **LANGKAH 3: Setup Virtual Environment** (SATU KALI SAJA)
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**Anda akan melihat:**
```
(venv) C:\Users\ahnaf ariacheda\Documents\Project Jawir>
```

### **LANGKAH 4: Jalankan Aplikasi**
```bash
python main.py --create-sample
```

### **LANGKAH 5: Lihat Hasil**
- Di console: model comparison dan best model
- Di file: `output/results.csv` berisi hasil evaluation

---

## 🎯 COMMAND REFERENCE

### **YANG PALING SERING DIGUNAKAN:**

```bash
# Jalankan dengan sample data (PALING MUDAH)
python main.py --create-sample

# Jalankan dengan data Anda sendiri
python main.py --data data/your_file.csv

# Debug mode (lihat semua detail log)
python main.py --create-sample --debug

# Jalankan tests
pytest test_suite.py -v

# Lihat coverage
pytest test_suite.py -v --cov
```

---

## 📊 EXPECTED OUTPUT

Saat menjalankan `python main.py --create-sample`, Anda akan lihat:

```
======================================================================
STARTING REPP FULL PIPELINE
======================================================================

📊 STEP 1: Loading data
✓ Data loading successful
✓ Data validation passed
  - Rows: 100
  - Columns: 6
  - Duplicates: 0
  - Numeric columns: 6

🔧 STEP 2: Preprocessing data
  Initial data shape: (100, 5)
  - Removing duplicates...
    ✓ Removed 0 duplicate rows
  - Handling missing values (strategy: mean)...
    ✓ Missing values handled
  - Splitting train-test data (80-20)...
    ✓ Train set: (80, 5)
    ✓ Test set: (20, 5)
  - Fitting scaler (StandardScaler)...
    ✓ Data normalized (scaled)
✓ Preprocessing completed

🤖 STEP 3: Training models
  1. Training linear_regression...
     ✓ linear_regression trained
  2. Training random_forest...
     ✓ random_forest trained
✓ Model training completed (2 models)

📈 STEP 4: Evaluating models
  - Predicting with linear_regression...
  - Predicting with random_forest...
  - Comparing models...
✓ Evaluation completed

======================================================================
MODEL EVALUATION RESULTS:
======================================================================
            model         rmse          mae    r2_score      mape
linear_regression    25000.50    18000.30        0.9234    0.1534
   random_forest     22000.75    15000.20        0.9512    0.1245
======================================================================

🏆 BEST MODEL: random_forest (R² = 0.9512)
======================================================================

💾 Results saved to: C:\Users\ahnaf ariacheda\Documents\Project Jawir\output\results.csv

✅ REPP PIPELINE COMPLETED SUCCESSFULLY!
```

---

## 📁 FILE GUIDE BY PURPOSE

### **Untuk MEMAHAMI APPLICATION:**
1. Baca `README.md` (overview)
2. Baca `SUMMARY.md` (requirements cover)
3. Baca `RUN_GUIDE.md` (cara jalankan)

### **Untuk MENJALANKAN APPLICATION:**
1. Fokus: `main.py` (file yang dijalankan)
2. Setup: `requirements.txt` (dependencies)
3. Check: `RUN_GUIDE.md` (step by step)

### **Untuk MEMAHAMI CODE:**
1. Mulai dari `main.py` (lihat alur/flow)
2. Baca docstring di masing-masing file
3. Lihat `test_suite.py` (contoh penggunaan)

### **Untuk TESTING:**
1. Jalankan: `pytest test_suite.py -v`
2. Detail: `PROJECT_DOCUMENTATION.md` (section 6)

---

## ⚡ FASTEST WAY TO RUN (Copy-Paste)

Jika Anda ingin langsung menjalankan tanpa setup panjang:

```bash
cd "c:\Users\ahnaf ariacheda\Documents\Project Jawir" && python -m venv venv && venv\Scripts\activate && pip install -r requirements.txt && python main.py --create-sample
```

(One-liner command - copy & paste di Command Prompt)

---

## ✅ YANG PERLU DIKETAHUI

1. **main.py adalah file yang dijalankan** - file inilah yang mengorkestrasi semua modul
2. **Semua file dalam 1 folder** - tidak tersebar di berbagai tempat
3. **Auto-generated folders** - `data/` dan `output/` dibuat otomatis saat first run
4. **Virtual environment penting** - selalu activate sebelum run
5. **Dependencies dari requirements.txt** - install satu kali saja

---

## 🎓 UNTUK PRESENTASI KULIAH

### **Demo 5 Menit:**

1. **Setup (1 menit)**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Run (1 menit)**
   ```bash
   python main.py --create-sample
   ```

3. **Show Results (2 menit)**
   - Jelaskan output di console
   - Buka csv hasil
   - Tunjukkan model terbaik

4. **Run Tests (1 menit)**
   ```bash
   pytest test_suite.py -v
   ```

---

## 🔗 FILE RELATIONSHIPS

```
main.py (ORCHESTRATOR)
    ↓
    ├─→ config.py           (read configuration)
    ├─→ exceptions.py       (catch errors)
    ├─→ data_manager.py     (load & validate data)
    ├─→ preprocessor.py     (transform data)
    ├─→ feature_engineer.py (select features)
    ├─→ model_manager.py    (train models)
    └─→ evaluator.py        (evaluate results)

test_suite.py (TESTING)
    ↓
    Tests semua modules di atas
```

---

## 🎁 BONUS: EXAMPLE CUSTOM DATA

Jika ingin menggunakan data sendiri, format CSV harus:

```csv
square_feet,bedrooms,bathrooms,year_built,garage_cars,price
1000,2,1,1980,1,50000
1500,3,2,2000,2,150000
2000,4,3,2020,2,350000
```

Kemudian jalankan:
```bash
python main.py --data data/my_data.csv
```

---

## 💯 READY TO GO!

**Jalankan sekarang:**
```bash
python main.py --create-sample
```

Untuk detail lengkap, buka `RUN_GUIDE.md` 📖

**Happy Coding! 🚀**
