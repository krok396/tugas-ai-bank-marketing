# To-Do List — Anggota 2

**Proyek:** Tugas Besar Artificial Intelligence — Klasifikasi UCI Bank Marketing (`bank-full.csv`)  
**Mata Kuliah:** Artificial Intelligence — Informatika, Universitas Widyatama (2025–2026)  
**Partner:** Anggota 1 / Ketua Kelompok (lihat `TODO_Anggota1_Ketua.md`)  
**Deadline:** Minggu ke-15 Perkuliahan (`kuliahonline.widyatama.ac.id`)

> **Cara Menggunakan File Ini:** Centang setiap kotak `- [ ]` menjadi `- [x]` setelah selesai. Perhatikan bagian **Titik Sinkronisasi** di tiap fase agar pekerjaanmu dan Anggota 1 selalu selaras dan tidak bentrok di Git.

---

## Ringkasan Tanggung Jawab Utama
- Eksperimen perbandingan rasio split **75:25**, **80:20**, dan **90:10** (+ opsional `class_weight="balanced"` atau model pembanding)
- Review `preprocess.py` & `train.py` agar siap dipakai pada versi final
- Uji *clean run* di laptop sendiri & ambil *screenshot* output terminal + grafik
- Penyusunan contoh **perhitungan manual Logistic Regression** (1 baris sampel dari `data_test.csv`)
- Penyusunan **File Presentasi (`Presentasi_Tugas_AI.pptx`)** termasuk **Tabel 1** jobdesk anggota
- Verifikasi isi arsip sebelum diunggah Ketua
- Demo presentasi bagian: `train.py`, rancangan model/preprocessing, dan perhitungan manual

---

## Fase 1 — Eksperimen Split & Review `preprocess.py` / `train.py` (Hari 1–2)

### Daftar Tugas
- [x] **1.1 Tarik kondisi repo terbaru** (`git pull origin main`).
- [x] **1.2 Review `preprocess.py` dan `train.py`:**
  - *Petunjuk:* Pastikan `preprocess.py` memetakan target `no -> 0`, `yes -> 1` tanpa mengubah struktur kolom input, menggunakan `StandardScaler` untuk fitur numerik dan `OneHotEncoder(handle_unknown="ignore")` untuk fitur kategorikal. Pastikan `train.py` mencetak akurasi train & `classification_report` lalu menyimpan `model_bank.joblib`.
- [x] **1.3 Buat dan jalankan script eksperimen perbandingan rasio split** (mis. `eksperimen_split.py`):
  - *Petunjuk:* Gunakan dataset utuh `bank_extracted/bank-full.csv` (jangan potong baris). Jalankan `train_test_split(..., stratify=y, random_state=42)` untuk 3 rasio wajib:
    - **75:25** (`test_size=0.25`)
    - **80:20** (`test_size=0.20`)
    - **90:10** (`test_size=0.10`)
  - Catat **Accuracy**, **Precision**, dan **Recall** (khususnya kelas `yes` dan/atau rata-rata macro) untuk setiap rasio.
- [x] **1.4 *(Opsional tapi disarankan)* Uji efek *imbalanced dataset* (~88,3% `no` vs ~11,7% `yes`):**
  - *Petunjuk:* Bandingkan `LogisticRegression` default dengan `LogisticRegression(class_weight="balanced")` atau 1 model pembanding (mis. `RandomForestClassifier` / `DecisionTreeClassifier`) agar punya analisis kuat saat tanya jawab dosen.
- [x] **1.5 Simpan ringkasan tabel hasil eksperimen** (mis. ke CSV atau catatan rapi) dan buat grafik batang perbandingan jika perlu untuk slide.

### Kriteria Selesai (*Definition of Done*)
- Semua 3 rasio split (**75:25**, **80:20**, **90:10**) sudah diuji dengan `stratify` dan `random_state=42`.
- Ada tabel perbandingan lengkap berisi **Accuracy, Precision, Recall** untuk tiap rasio.
- Sudah dipilih 1 rasio split terbaik beserta alasannya.

### Titik Sinkronisasi (Fase 1)
- **Diskusi dengan Anggota 1:** Sepakati rasio split terbaik. Jika rasio terbaik bukan 80:20, perbarui `test_size` di `split_data.py`, lalu jalankan ulang `split_data.py` → `train.py` → `test.py` agar `data_train.csv`, `data_test.csv`, `model_bank.joblib`, dan `hasil_prediksi_test.csv` konsisten.
- **Push:** Commit dan push script eksperimen (serta pembaruan `split_data.py`/`model_bank.joblib` jika ada perubahan rasio) ke `main`.

---

## Fase 2 — Uji Clean Run di Laptop Sendiri & Screenshot Output (Hari 2–3)

### Daftar Tugas
- [x] **2.1 Tunggu Anggota 1 selesai push `test.py` (tanpa BOM), `requirements.txt`, dan `README.md`** lalu lakukan `git pull origin main` (atau clone ulang di folder baru).
- [x] **2.2 Lakukan *clean test* mengikuti `README.md` persis:**
  - *Petunjuk:* Buat virtual environment bersih (`python -m venv venv`), install `pip install -r requirements.txt`, lalu jalankan berurutan:
    1. `python split_data.py`
    2. `python train.py`
    3. `python test.py`
- [x] **2.3 Verifikasi seluruh output yang dihasilkan:**
  - Cek jumlah baris `data_train.csv` + `data_test.csv` = **45.211**.
  - Cek `model_bank.joblib`, `hasil_prediksi_test.csv`, dan `confusion_matrix.png` berhasil dibuat tanpa error.
- [ ] **2.4 Ambil *screenshot* rapi** (font terminal terbaca jelas, tidak terpotong) untuk Slide Presentasi:
  - Screenshot eksekusi & output terminal `split_data.py`
  - Screenshot eksekusi & output terminal `train.py`
  - Screenshot eksekusi & output terminal `test.py`
  - Screenshot cuplikan isi `hasil_prediksi_test.csv` dan gambar `confusion_matrix.png`

### Kriteria Selesai (*Definition of Done*)
- Program terbukti berjalan nol error di 2 laptop berbeda (laptop Anggota 1 & laptopmu).
- Semua screenshot output siap dimasukkan ke slide presentasi.

### Titik Sinkronisasi (Fase 2)
- **Laporkan ke Anggota 1:** Beri tahu jika ada langkah di `README.md` atau paket di `requirements.txt` yang kurang/error saat *clean test*.

---

## Fase 3 — Contoh Perhitungan Manual Logistic Regression (Hari 3–4)

### Daftar Tugas
- [x] **3.1 Pilih 1 baris sampel dari `data_test.csv` versi final** (misalnya baris pertama / `index=0`, catat seluruh 16 nilai fitur dan label aktual `y`).
- [x] **3.2 Ambil parameter model asli dari `model_bank.joblib`** agar hitungan manual 100% cocok dengan program:
  - *Petunjuk:* Dari objek `Pipeline` di `model_bank.joblib`, akses `named_steps["prep"]` untuk mengambil `mean_` & `scale_` dari `StandardScaler` serta daftar kategori dari `OneHotEncoder`, dan akses `named_steps["clf"]` untuk mengambil bobot `coef_[0]` serta bias `intercept_[0]`.
- [x] **3.3 Susun langkah perhitungan manual dari input sampai output secara runtut:**
  1. **Standardisasi fitur numerik (`StandardScaler`):** $x'_j = \frac{x_j - \mu_j}{\sigma_j}$ untuk ketujuh fitur numerik (`age`, `balance`, `day`, `duration`, `campaign`, `pdays`, `previous`).
  2. **Pengkodean fitur kategorikal (`OneHotEncoder`):** tunjukkan kolom kategori yang aktif bernilai `1` (sedangkan kategori lainnya bernilai `0` sehingga kontribusinya `0`).
  3. **Kombinasi linear:** $z = \sum (w_i \cdot x'_i) + b$.
  4. **Fungsi sigmoid:** $\sigma(z) = \frac{1}{1 + e^{-z}}$ untuk memperoleh probabilitas kelas `yes (1)`.
  5. **Keputusan kelas akhir:** `yes (1)` jika $\sigma(z) \ge 0.5$, selain itu `no (0)`.
- [x] **3.4 Verifikasi kecocokan:** bandingkan hasil probabilitas & kelas dari hitungan manual dengan `model.predict_proba()` dan `model.predict()` pada baris yang sama.

### Kriteria Selesai (*Definition of Done*)
- Seluruh 5 langkah perhitungan tertulis rapi (bisa dalam tabel/catatan Markdown atau langsung di draft slide).
- Hasil perhitungan manual identik dengan output `model_bank.joblib` pada baris sampel tersebut.

### Titik Sinkronisasi (Fase 3)
- **Kirim ke Anggota 1:** Minta Anggota 1 me-review angka perhitungan manual agar tidak ada salah hitung sebelum masuk ke slide presentasi.

---

## Fase 4 — Penyusunan File Presentasi (Slide) (Hari 4–5)

### Daftar Tugas
- [ ] **4.1 Susun `Presentasi_Tugas_AI.pptx`** dengan alur presentasi yang ringkas dan mudah dipresentasikan dalam 5–10 menit:
  - *Petunjuk — Konten wajib di Slide:*
    1. **Slide Judul:** Judul studi kasus, Nama & NIM kedua anggota, Kelas, Universitas Widyatama.
    2. **Latar Belakang & Dataset:** Pemilihan UCI Bank Marketing (`bank-full.csv`, 45.211 baris, 16 fitur + target `y`, ketimpangan kelas 88,3% vs 11,7%).
    3. **Preprocessing & Splitting:** `StandardScaler`, `OneHotEncoder`, mapping target, dan *stratified split*.
    4. **Rancangan Model:** Pipeline Logistic Regression & alasan pemilihannya.
    5. **Tabel Perbandingan Eksperimen Split:** Hasil **75:25**, **80:20**, dan **90:10** (Accuracy, Precision, Recall) + alasan pemilihan rasio terbaik (+ pembanding jika ada).
    6. **Contoh Perhitungan Manual (Input → Output):** Ringkasan 5 langkah dari Fase 3 sampai keputusan kelas akhir + verifikasi kecocokan dengan model.
    7. **Screenshot Output Program:** Tampilan terminal `train.py`, `test.py`, `hasil_prediksi_test.csv`, dan `confusion_matrix.png`.
    8. **Tabel 1 — Deskripsi Pekerjaan Anggota Kelompok:** Isi lengkap kolom **NPM | Nama | Pekerjaan | Rincian Pekerjaan** sesuai template di `Project Plan.md`.
    9. **Kesimpulan:** Ringkasan performa model dan potensi pengembangan (mis. penanganan *imbalanced class*).
- [ ] **4.2 Kirim `Presentasi_Tugas_AI.pptx` ke Anggota 1** untuk *cross-check* angka dengan Poster.

### Kriteria Selesai (*Definition of Done*)
- `Presentasi_Tugas_AI.pptx` memuat seluruh komponen wajib (perhitungan manual, screenshot program, tabel eksperimen, dan Tabel 1 jobdesk anggota).
- Semua angka metrik persis sama dengan Poster buatan Anggota 1.

### Titik Sinkronisasi (Fase 4)
- **Cross-check dua arah:** Kamu cek Poster Laporan (`Poster_Laporan_AI.pdf`) buatan Anggota 1; Anggota 1 cek Slide Presentasi buatanmu.

---

## Fase 5 — Verifikasi Arsip Sebelum Upload (Hari 6 / Sebelum Minggu ke-15)

### Daftar Tugas
- [ ] **5.1 Kirim versi final `Presentasi_Tugas_AI.pptx`** (dan script eksperimen jika disertakan) ke Anggota 1.
- [ ] **5.2 Lakukan pengecekan silang arsip** yang sudah dikemas oleh Anggota 1:
  - Cek format nama file persis: `tugas.AI.Reg[A, B1, B2].Kelas.NIM1.NIM2.<ekstensi>`.
  - Ekstrak arsip di folder sementara, pastikan seluruh file wajib ada (`Pernyataan_Anti_Plagiarisme.pdf`, `Poster_Laporan_AI.pdf`, `Presentasi_Tugas_AI.pptx`, `data_train.csv`, `data_test.csv`, `hasil_prediksi_test.csv`, source code, `model_bank.joblib`, `requirements.txt`, `README.md`).
  - Pastikan tidak ada folder sampah (`.git/`, `__pycache__/`, `venv/`, `.vscode/`, `TODO_*.md`).
- [ ] **5.3 Konfirmasi bukti upload** di `kuliahonline.widyatama.ac.id` dari Anggota 1.

### Kriteria Selesai (*Definition of Done*)
- Arsip sudah terverifikasi lengkap, bersih, tidak corrupt, dan sudah terunggah sebelum deadline Minggu ke-15.

---

## Fase 6 — Gladi Resik Demo & Tanya Jawab (Hari 7 / H-1 Presentasi)

### Daftar Tugas
- [ ] **6.1 Latihan demo eksekusi `train.py`** dan jelaskan alur `preprocess.py` → `Pipeline` → `model_bank.joblib` serta perhitungan manual dalam total durasi 5–10 menit bersama Anggota 1.
- [ ] **6.2 Siapkan jawaban untuk pertanyaan dosen di area tanggung jawabmu:**
  - Mengapa menggunakan `stratify=df["y"]` saat membagi data? (Menjaga proporsi 88,3% `no` : 11,7% `yes` tetap sama di train & test).
  - Mengapa `StandardScaler` hanya di-`fit` pada Data Train (melalui `Pipeline`) bukan pada seluruh dataset? (Mencegah *data leakage*).
  - Bagaimana cara kerja `OneHotEncoder(handle_unknown="ignore")` dan fungsi sigmoid $\sigma(z) = \frac{1}{1 + e^{-z}}$ pada Logistic Regression?
- [ ] **6.3 Latihan tanya jawab silang** dengan Anggota 1 agar kamu juga bisa menjawab pertanyaan seputar evaluasi `test.py` dan Poster.
