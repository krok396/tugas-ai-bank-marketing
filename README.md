# Klasifikasi UCI Bank Marketing (`bank-full.csv`)

Proyek Tugas Besar Mata Kuliah **Artificial Intelligence** — Informatika, Universitas Widyatama (2025–2026).

## 1. Deskripsi Proyek & Dataset
Program ini membangun model klasifikasi **Logistic Regression** untuk memprediksi apakah nasabah akan berlangganan deposito berjangka (`y`: `yes` atau `no`) menggunakan dataset **UCI Bank Marketing** (`bank_extracted/bank-full.csv`):
- **Jumlah data:** 45.211 baris (*instance*)
- **Jumlah kolom:** 17 kolom (16 fitur input + 1 kolom target `y`)
- **Distribusi kelas:** ~88,30% `no` dan ~11,70% `yes` (*imbalanced dataset*)
- **Rasio split terpilih:** **75:25** (`stratify=df["y"]`, `random_state=42`) → 33.908 baris Data Train dan 11.303 baris Data Test

---

## 2. Struktur Repositori
```text
tugas-ai-bank-marketing/
├── bank_extracted/              # Dataset asli UCI Bank Marketing (bank-full.csv)
├── docs/                        # Dokumen rencana kerja & checklist internal
├── experiments/                 # Script, tabel CSV, & grafik eksperimen rasio split/model
├── screenshot/                  # Screenshot output program untuk presentasi
├── split_data.py                # Pembagian data stratified 75:25
├── preprocess.py                # Mapping target, StandardScaler, & OneHotEncoder
├── train.py                     # Pelatihan Pipeline Logistic Regression
├── test.py                      # Evaluasi Data Test, ekspor prediksi CSV & confusion matrix
├── data_train.csv               # Data Train (33.908 baris)
├── data_test.csv                # Data Test (11.303 baris)
├── hasil_prediksi_test.csv      # Hasil prediksi Data Test + probabilitas
├── model_bank.joblib            # Model Logistic Regression terlatih
├── confusion_matrix.png         # Visualisasi Confusion Matrix Data Test
├── requirements.txt             # Daftar dependensi Python
└── README.md
```

---

## 3. Penjelasan File Program
- `split_data.py` — Membaca `bank_extracted/bank-full.csv`, membagi data secara *stratified* dengan rasio 75:25 (`test_size=0.25`, `random_state=42`), dan menyimpannya ke `data_train.csv` dan `data_test.csv`.
- `preprocess.py` — Memuat `data_train.csv` & `data_test.csv`, memetakan target `no -> 0` dan `yes -> 1`, serta membangun `ColumnTransformer` (`StandardScaler` untuk fitur numerik dan `OneHotEncoder(handle_unknown="ignore")` untuk fitur kategorikal).
- `train.py` — Melatih `Pipeline` (`preprocess` + `LogisticRegression(max_iter=1000, random_state=42)`) pada Data Train, mencetak akurasi & `classification_report`, lalu menyimpan model ke `model_bank.joblib`.
- `test.py` — Memuat `model_bank.joblib`, mengevaluasi model pada Data Test (Accuracy, Precision, Recall, Confusion Matrix, `classification_report`), mengekspor hasil prediksi ke `hasil_prediksi_test.csv`, dan menyimpan visualisasi ke `confusion_matrix.png`.
- `experiments/eksperimen_split.py` — Script eksperimen pembanding rasio split (`75:25`, `80:20`, `90:10`) serta uji efek *imbalanced dataset* (`class_weight="balanced"` dan `RandomForestClassifier`).

---

## 4. Cara Instalasi
Disarankan menggunakan virtual environment Python:

```bash
python -m venv venv
# Windows (PowerShell):
.\venv\Scripts\Activate.ps1
# Linux / macOS:
source venv/bin/activate

pip install -r requirements.txt
```

---

## 5. Urutan Menjalankan Program
Jalankan perintah berikut secara berurutan dari direktori utama repositori:

```bash
python split_data.py
python train.py
python test.py
```

*(Opsional)* Untuk menjalankan ulang eksperimen perbandingan rasio split dan model:

```bash
python experiments/eksperimen_split.py
```

---

## 6. File Output yang Dihasilkan
- `data_train.csv` & `data_test.csv` — Hasil pembagian dataset (33.908 baris train, 11.303 baris test).
- `model_bank.joblib` — Model `Pipeline` Logistic Regression terlatih.
- `hasil_prediksi_test.csv` — Salinan `data_test.csv` yang dilengkapi kolom `prediksi_kode` (`0`/`1`), `prediksi_label` (`no`/`yes`), dan `probabilitas_yes`.
- `confusion_matrix.png` — Visualisasi *confusion matrix* pada Data Test.
- `experiments/hasil_eksperimen_*.csv` & `experiments/grafik_eksperimen_*.png` — Ringkasan tabel & grafik batang hasil eksperimen.
