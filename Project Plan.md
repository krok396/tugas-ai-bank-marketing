# Planning & Alur Kerja — Tugas Besar Artificial Intelligence

**Mata Kuliah:** Artificial Intelligence — Informatika, Universitas Widyatama (2025–2026)  
**Repositori:** `krok396/tugas-ai-bank-marketing`  
**Studi Kasus:** Klasifikasi (*Classification*) — UCI Bank Marketing (`bank-full.csv`)  
**Anggota Kelompok:** 2 Mahasiswa (Satu Kelas)  
**Deadline Pengumpulan:** Minggu ke-15 Perkuliahan (`kuliahonline.widyatama.ac.id`)

---

## 1. Aturan Utama & Ketentuan Wajib

- **Kelompok:** 2 orang dalam satu kelas yang sama (nilai kelompok bersifat seragam).
- **Orisinalitas:** Mutlak **NO PLAGIARISM** (wajib melampirkan pernyataan anti-plagiarisme bertanda tangan ketua kelompok).
- **Dataset:** Minimal 10 atribut dan 5.000 instance, digunakan **seluruhnya** tanpa dipotong sembarangan. Struktur data input (`.csv`/`.xlsx`/`.xls`/`.mat`/`.txt`) tidak boleh diubah.
- **Workflow Riset:** `Data` → `Training Set` & `Test Set` → `Model Development` → `Model Evaluation` → `Performance Measures` (**Accuracy, Precision, Recall**).
- **Format Nama File Arsip (Wajib Persis — Salah = Tidak Dinilai):**
  `tugas.AI.Reg[A, B1, B2].Kelas.NIM1.NIM2.<ekstensi>`  
  *(Konfirmasi ke dosen/asisten bila ada ketentuan penamaan khusus untuk kelompok 2 orang. Ekstensi yang diperbolehkan: `.zip`, `.rar`, `.7z`, `.tar.gz`.)*

---

## 2. Status Repositori Saat Ini

### Sudah Selesai
- [x] Dataset legal dan terverifikasi: `bank_extracted/bank-full.csv` (**45.211 baris**, **17 kolom**: 16 fitur + 1 target `y`).
- [x] Script pembagian data `split_data.py` (rasio **80:20** dengan `stratify=df["y"]`, menghasilkan `data_train.csv` sebanyak 36.168 baris dan `data_test.csv` sebanyak 9.043 baris).
- [x] Modul preprocessing `preprocess.py` (`StandardScaler` untuk numerik, `OneHotEncoder(handle_unknown="ignore")` untuk kategorikal, mapping target `no -> 0`, `yes -> 1`).
- [x] Script pelatihan `train.py` (`Pipeline` + `LogisticRegression`) dan model tersimpan `model_bank.joblib`.
- [x] Script pengujian `test.py` (menampilkan akurasi, `confusion_matrix`, dan `classification_report`).

### Masih Perlu Dilengkapi
- [ ] Hapus karakter UTF-8 BOM di baris pertama `test.py`.
- [ ] Ekspor seluruh hasil prediksi Data Test ke file `hasil_prediksi_test.csv` di `test.py`.
- [ ] Tambahkan visualisasi grafik/plot evaluasi (misalnya *confusion matrix* disimpan sebagai PNG).
- [ ] Uji perbandingan rasio split standar **75:25**, **80:20**, dan **90:10** (serta evaluasi efek *imbalanced dataset*: 88,3% `no` vs 11,7% `yes`).
- [ ] Buat `requirements.txt` dan `README.md` (petunjuk instalasi dan menjalankan program).
- [ ] Susun contoh perhitungan manual Logistic Regression (input sampai output).
- [ ] Buat **Poster Laporan Tugas** dan **File Presentasi (Slide)**.
- [ ] Siapkan surat **Pernyataan Anti-Plagiarisme** bertanda tangan ketua kelompok.

---

## 3. Alur Kerja & Rencana Eksekusi (6 Fase)

### Fase 1 — Finalisasi Kode & Eksperimen Perbandingan (Hari 1–2)
- [ ] Bersihkan BOM pada `test.py` dan simpan ulang dalam format UTF-8 standar.
- [ ] Perbarui `test.py` agar menyimpan seluruh prediksi kelas Data Test ke `hasil_prediksi_test.csv`.
- [ ] Tambahkan pembuatan gambar grafik *confusion matrix* (opsional namun sangat membantu untuk poster dan slide).
- [ ] Jalankan eksperimen pada rasio split **75:25**, **80:20**, dan **90:10**; catat **Accuracy, Precision, dan Recall** masing-masing.
- [ ] *(Opsional)* Bandingkan dengan parameter `class_weight="balanced"` atau 1 algoritma pembanding (mis. Random Forest / Decision Tree).
- [ ] Pilih hasil pengujian terbaik dan kunci versi final `data_train.csv`, `data_test.csv`, `model_bank.joblib`, dan `hasil_prediksi_test.csv`.

### Fase 2 — Dokumentasi Teknis & Uji Laptop Standar (Hari 2–3)
- [ ] Buat `requirements.txt` berisi pustaka yang dipakai (`pandas`, `scikit-learn`, `joblib`, `matplotlib`/`seaborn`).
- [ ] Buat `README.md` berisi penjelasan singkat proyek, cara instalasi, dan perintah menjalankan `split_data.py` → `train.py` → `test.py`.
- [ ] Lakukan *clean test* di laptop anggota satunya untuk memastikan program berjalan lancar tanpa error di komputer standar.
- [ ] Ambil *screenshot* output terminal (`train.py` & `test.py`) serta grafik evaluasi untuk slide presentasi.

### Fase 3 — Contoh Perhitungan Manual (Hari 3–4)
- [ ] Ambil 1 baris sampel dari `data_test.csv`.
- [ ] Tuliskan langkah perhitungan manual Logistic Regression dari input sampai output:
  1. Standardisasi fitur numerik (`StandardScaler`)
  2. Pengkodean fitur kategorikal (`OneHotEncoder`)
  3. Kombinasi linear $z = w \cdot x + b$
  4. Fungsi sigmoid $\sigma(z) = \frac{1}{1 + e^{-z}}$
  5. Penentuan kelas akhir (`yes` jika $\sigma(z) \ge 0.5$, selain itu `no`)
- [ ] Cocokkan hasil perhitungan manual dengan prediksi model agar konsisten saat presentasi.

### Fase 4 — Produksi Poster Laporan & Slide Presentasi (Hari 4–5)
- [ ] **Poster Laporan Tugas** (minimal memuat):
  - Deskripsi masalah (studi kasus Bank Marketing)
  - Proses *data pre-processing* (`StandardScaler` & `OneHotEncoder`)
  - Rancangan metode dan model klasifikasi (*Pipeline* Logistic Regression)
  - Akurasi (serta Precision, Recall, dan *confusion matrix*) yang didapat
  - Kesimpulan
- [ ] **File Presentasi** (minimal memuat):
  - Proses pemilihan, *preprocessing*, dan *splitting* dataset
  - Tabel perbandingan hasil eksperimen rasio split
  - Contoh perhitungan manual dari input sampai diperoleh output
  - *Screenshot* output program ketika dijalankan
  - Tabel deskripsi detail pekerjaan anggota kelompok (**Tabel 1**)

### Fase 5 — Pengemasan Arsip & Upload (Hari 6 / Sebelum Minggu ke-15)
- [ ] Siapkan dan tanda tangani **Pernyataan Anti-Plagiarisme** oleh ketua kelompok.
- [ ] Salin semua berkas wajib ke satu folder bersih (tanpa `.git/`, `__pycache__/`, atau `venv/`).
- [ ] Kompres ke `.zip` / `.rar` / `.7z` / `.tar.gz` dengan format nama file yang tepat.
- [ ] Lakukan pengecekan silang isi arsip bersama anggota lain.
- [ ] Unggah arsip oleh ketua kelompok ke `kuliahonline.widyatama.ac.id`.

### Fase 6 — Gladi Resik Demo & Persiapan Tanya Jawab (Hari 7 / H-1 Presentasi)
- [ ] Latihan demo eksekusi `train.py` dan `test.py` (durasi 5–10 menit).
- [ ] Persiapkan jawaban untuk 3 fokus penilaian dosen:
  1. Cara memandang dan memahami masalah (kasus klasifikasi nasabah deposito & ketimpangan kelas 88,3% vs 11,7%).
  2. Cara mendesain solusi (alasan *preprocessing*, *stratified split*, pemilihan Logistic Regression, dan logika hitungannya).
  3. Cara mengimplementasikannya ke dalam program (alur kode dari `split_data.py` hingga `hasil_prediksi_test.csv`).

---

## 4. Matriks Pembagian Kerja (2 Orang)

| Fase | Anggota 1 (Ketua Kelompok) | Anggota 2 | Sinkronisasi |
| :--- | :--- | :--- | :--- |
| **Fase 1** | Revisi `test.py` (hapus BOM, ekspor `hasil_prediksi_test.csv`, plot *confusion matrix*) | Jalankan eksperimen split 75:25, 80:20, 90:10 & catat metrik evaluasi | Sepakati hasil terbaik & *push* ke `main` |
| **Fase 2** | Tulis `requirements.txt` & `README.md` | *Clone* ulang di laptop sendiri, tes eksekusi penuh, ambil *screenshot* output | Pastikan nol error di 2 laptop |
| **Fase 3** | Review konsistensi angka & metrik | Susun contoh perhitungan manual Logistic Regression (1 sampel data) | Validasi kesesuaian hasil dengan model |
| **Fase 4** | Desain **Poster Laporan Tugas** | Susun **File Presentasi (Slide)** termasuk Tabel 1 jobdesk | *Cross-check* angka di poster & slide |
| **Fase 5** | Tanda tangani anti-plagiarisme, kemas arsip, verifikasi nama file, upload | Verifikasi kelengkapan isi arsip sebelum diunggah | Konfirmasi bukti upload Kuliah Online |
| **Fase 6** | Fokus demo `test.py`, evaluasi, & poster | Fokus demo `train.py`, rancangan model, & perhitungan manual | Latihan tanya jawab silang |

### Template Tabel 1 — Deskripsi Pekerjaan Anggota (Untuk Slide Presentasi)

| NPM | Nama | Pekerjaan | Rincian Pekerjaan |
| :--- | :--- | :--- | :--- |
| `[NPM Anggota 1]` | `[Nama Anggota 1]` | Data Collection, Testing & Evaluasi | Validasi dataset `bank-full.csv` (45.211 baris, 17 kolom), `test.py` (evaluasi Accuracy/Precision/Recall, ekspor `hasil_prediksi_test.csv`, plot *confusion matrix*) |
| `[NPM Anggota 1]` | `[Nama Anggota 1]` | Dokumentasi, Poster & Pengumpulan | `README.md`, `requirements.txt`, desain Poster Laporan, pernyataan anti-plagiarisme, pengemasan & upload arsip |
| `[NPM Anggota 2]` | `[Nama Anggota 2]` | Splitting, Preprocessing & Training | `split_data.py` (eksperimen 75:25, 80:20, 90:10), `preprocess.py` (`load_split_data()`, `build_preprocessor()`), `train.py` (Pipeline Logistic Regression & penyimpanan `model_bank.joblib`) |
| `[NPM Anggota 2]` | `[Nama Anggota 2]` | Perhitungan Manual & Presentasi | Contoh perhitungan manual input–output Logistic Regression, uji program & *screenshot* output, penyusunan slide presentasi |

---

## 5. Spesifikasi Input/Output Program & Penilaian

| Tahap | Input Wajib | Output Wajib |
| :--- | :--- | :--- |
| **Training** | `data_train.csv` (struktur data asli tidak diubah) | Model klasifikasi (`model_bank.joblib`), output kelas data training, akurasi data training, grafik/plot *(opsional)* |
| **Testing** | `data_test.csv` (struktur data asli tidak diubah) | Output kelas data testing (`hasil_prediksi_test.csv`), akurasi data testing (+ Precision & Recall), grafik/plot *(opsional)* |

**Komponen Penilaian:**
- **Akurasi (51% – 100%):** Dinilai dari akurasi prediksi *classifier* pada Data Test.
- **Presentasi (0% – 100%):** Demo program dan tanya jawab bersama Dosen & Asisten Dosen.

---

## 6. Checklist Final Sebelum Upload

- [ ] `Pernyataan_Anti_Plagiarisme.pdf` (sudah ditandatangani ketua kelompok)
- [ ] `Poster_Laporan_AI.pdf` (softcopy poster laporan)
- [ ] `Presentasi_Tugas_AI.pptx` (file presentasi lengkap dengan Tabel 1 & contoh perhitungan)
- [ ] `data_train.csv` & `data_test.csv` (utuh, struktur data asli tidak diubah)
- [ ] `hasil_prediksi_test.csv` (output prediksi kelas terbaik terhadap Data Test)
- [ ] Source code (`split_data.py`, `preprocess.py`, `train.py`, `test.py`), `model_bank.joblib`, `requirements.txt`, dan `README.md`
- [ ] Bebas folder sampah (`.git/`, `__pycache__/`, `venv/`)
- [ ] Format nama file arsip sudah diverifikasi persis: `tugas.AI.Reg[A, B1, B2].Kelas.NIM1.NIM2.<ekstensi>`
- [ ] Diunggah oleh ketua kelompok ke `kuliahonline.widyatama.ac.id` sebelum minggu ke-15
