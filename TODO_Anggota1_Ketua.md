# To-Do List — Anggota 1 (Ketua Kelompok)

**Proyek:** Tugas Besar Artificial Intelligence — Klasifikasi UCI Bank Marketing (`bank-full.csv`)  
**Mata Kuliah:** Artificial Intelligence — Informatika, Universitas Widyatama (2025–2026)  
**Partner:** Anggota 2 (lihat `TODO_Anggota2.md`)  
**Deadline:** Minggu ke-15 Perkuliahan (`kuliahonline.widyatama.ac.id`)

> **Cara Menggunakan File Ini:** Centang setiap kotak `- [ ]` menjadi `- [x]` setelah selesai. Perhatikan bagian **Titik Sinkronisasi** di tiap fase agar pekerjaanmu dan Anggota 2 tidak bentrok di Git dan angkanya selalu konsisten.

---

## Ringkasan Tanggung Jawab Utama
- Revisi `test.py` (hapus UTF-8 BOM, ekspor `hasil_prediksi_test.csv`, simpan grafik `confusion_matrix.png`)
- Dokumentasi teknis (`requirements.txt` dan `README.md`)
- Review angka hasil eksperimen & perhitungan manual milik Anggota 2
- Desain **Poster Laporan Tugas** (`Poster_Laporan_AI.pdf`)
- Surat **Pernyataan Anti-Plagiarisme** (ditandatangani ketua)
- Pengemasan arsip bersih & **upload ke `kuliahonline.widyatama.ac.id`**
- Demo presentasi bagian: `test.py`, metrik evaluasi, dan Poster Laporan

---

## Fase 1 — Finalisasi `test.py` & Sinkronisasi Model Terbaik (Hari 1–2)

### Daftar Tugas
- [ ] **1.1 Tarik kondisi repo terbaru** sebelum mulai mengedit (`git pull origin main`).
- [ ] **1.2 Hapus UTF-8 BOM pada `test.py`:**
  - *Petunjuk:* Saat ini baris pertama `test.py` punya karakter tersembunyi UTF-8 BOM (`EF BB BF`) sebelum `import joblib`. Di VS Code, cek pojok kanan bawah (`UTF-8 with BOM`) → klik → pilih **Save with Encoding → UTF-8**.
- [ ] **1.3 Tambahkan ekspor seluruh prediksi Data Test ke `hasil_prediksi_test.csv`:**
  - *Petunjuk:* Jangan mengubah isi/struktur asli `data_test.csv`. Baca `data_test.csv` ke DataFrame baru, tambahkan kolom hasil prediksi kelas (mis. kode `0`/`1`, label `no`/`yes`, dan opsional probabilitas kelas `yes`), lalu simpan ke `hasil_prediksi_test.csv` dengan `index=False`.
- [ ] **1.4 Tambahkan metrik eksplisit & simpan grafik `confusion_matrix.png`:**
  - *Petunjuk:* Pastikan output terminal menampilkan **Accuracy**, **Precision**, dan **Recall** secara jelas. Untuk plot, gunakan `matplotlib` (dengan backend non-GUI seperti `Agg` agar aman dijalankan di laptop mana pun) dan `ConfusionMatrixDisplay` dari `sklearn.metrics`, lalu simpan sebagai `confusion_matrix.png`.
- [ ] **1.5 Jalankan `test.py` secara lokal** untuk memastikan tidak ada error dan kedua output (`hasil_prediksi_test.csv` & `confusion_matrix.png`) terbentuk dengan benar.

### Kriteria Selesai (*Definition of Done*)
- `test.py` tersimpan sebagai UTF-8 biasa (tanpa BOM).
- `hasil_prediksi_test.csv` memiliki jumlah baris persis sama dengan `data_test.csv` (tidak ada baris terpotong).
- `confusion_matrix.png` terbaca rapi (judul, label sumbu, dan angka jelas untuk dipakai di Poster & Slide).
- Struktur `data_train.csv` dan `data_test.csv` asli tidak berubah.

### Titik Sinkronisasi (Fase 1)
- **Push:** Commit dan push perubahan `test.py` ke `main`.
- **Tunggu Anggota 2:** Sepakati hasil eksperimen rasio split terbaik (**75:25**, **80:20**, atau **90:10**) dari Anggota 2. Jika rasio terbaik bukan 80:20, jalankan ulang `split_data.py` → `train.py` → `test.py` bersama agar `data_train.csv`, `data_test.csv`, `model_bank.joblib`, `hasil_prediksi_test.csv`, dan `confusion_matrix.png` terkunci pada versi final yang sama.

---

## Fase 2 — Dokumentasi Teknis (Hari 2–3)

### Daftar Tugas
- [ ] **2.1 Buat `requirements.txt`:**
  - *Petunjuk:* Cantumkan seluruh library Python yang dipakai oleh `split_data.py`, `preprocess.py`, `train.py`, `test.py`, dan script eksperimen Anggota 2 (minimal `pandas`, `scikit-learn`, `joblib`, `matplotlib`, `numpy`).
- [ ] **2.2 Buat `README.md`:**
  - *Petunjuk:* Tulis ringkas dan jelas agar dosen/asisten bisa langsung menjalankan program tanpa bingung. Minimal memuat:
    1. Deskripsi singkat proyek & dataset (`bank-full.csv`, 45.211 baris, 17 kolom).
    2. Penjelasan fungsi tiap file `.py`.
    3. Cara instalasi dependensi (`pip install -r requirements.txt`).
    4. Urutan perintah menjalankan program: `split_data.py` → `train.py` → `test.py`.
    5. Penjelasan file output yang dihasilkan (`model_bank.joblib`, `hasil_prediksi_test.csv`, `confusion_matrix.png`).

### Kriteria Selesai (*Definition of Done*)
- `requirements.txt` dan `README.md` sudah ada di root repositori.
- Instruksi di `README.md` cocok 100% dengan nama file dan output program versi final.

### Titik Sinkronisasi (Fase 2)
- **Push:** Commit dan push `requirements.txt` + `README.md` ke `main`.
- **Konfirmasi ke Anggota 2:** Minta Anggota 2 melakukan *clean test* (clone ulang / install di laptopnya mengikuti `README.md` persis) untuk membuktikan program berjalan mulus di 2 laptop berbeda. Perbaiki `README.md` atau `requirements.txt` bila Anggota 2 menemukan kendala.

---

## Fase 3 — Review Konsistensi Angka & Perhitungan Manual (Hari 3–4)

### Daftar Tugas
- [ ] **3.1 Tunggu draf perhitungan manual dari Anggota 2** (1 baris sampel dari `data_test.csv`).
- [ ] **3.2 Cek silang seluruh angka:**
  - *Petunjuk:* Pastikan nilai input sampel benar-benar berasal dari `data_test.csv` versi final, nilai $z$ dan sigmoid $\sigma(z)$ masuk akal, dan keputusan kelas manual (`no`/`yes`) sama persis dengan prediksi `model_bank.joblib` pada baris tersebut.
- [ ] **3.3 Cek konsistensi metrik evaluasi** antara output terminal `train.py`, `test.py`, tabel eksperimen split, dan `confusion_matrix.png`.

### Kriteria Selesai (*Definition of Done*)
- Tidak ada perbedaan angka (akurasi, precision, recall, jumlah baris, maupun hasil perhitungan manual) antara kode dan catatan yang akan masuk ke Poster & Slide.

### Titik Sinkronisasi (Fase 3)
- **Sinkronisasi dengan Anggota 2:** Beri tanda "OK / Final" pada angka metrik dan contoh perhitungan manual agar keduanya bisa langsung dipakai di Fase 4.

---

## Fase 4 — Produksi Poster Laporan Tugas (Hari 4–5)

### Daftar Tugas
- [ ] **4.1 Siapkan aset dari repo final:** ambil `confusion_matrix.png`, grafik/tabel perbandingan split dari Anggota 2, dan angka metrik final.
- [ ] **4.2 Desain Poster Laporan Tugas** (Canva / Figma / PowerPoint, ekspor ke PDF resolusi tinggi: `Poster_Laporan_AI.pdf`).
  - *Petunjuk — Konten wajib di Poster:*
    1. **Identitas:** Judul proyek, nama & NIM kedua anggota, kelas, mata kuliah, Universitas Widyatama.
    2. **Deskripsi Masalah:** Studi kasus UCI Bank Marketing (prediksi langganan deposito `y`, 45.211 instance, 16 fitur, kondisi kelas tidak seimbang ~88,3% `no` vs ~11,7% `yes`).
    3. **Data Pre-processing:** Pemetaan target (`no -> 0`, `yes -> 1`), `StandardScaler` untuk fitur numerik, `OneHotEncoder(handle_unknown="ignore")` untuk fitur kategorikal, dan *stratified split*.
    4. **Rancangan Metode & Model:** Alur *Classification Workflow* (`Data → Split → Model Development → Model Evaluation`) dan arsitektur `Pipeline` Logistic Regression.
    5. **Hasil Evaluasi:** Tabel perbandingan split (75:25, 80:20, 90:10), nilai **Accuracy, Precision, Recall** terbaik, dan gambar `confusion_matrix.png`.
    6. **Kesimpulan:** Ringkasan performa model dan catatan tentang pengaruh ketidakseimbangan kelas (*imbalanced class*) terhadap Precision/Recall kelas `yes`.
- [ ] **4.3 Kirim draf Poster ke Anggota 2** untuk *cross-check* angka dan typo.

### Kriteria Selesai (*Definition of Done*)
- File `Poster_Laporan_AI.pdf` selesai, teks terbaca jelas saat di-zoom, tidak ada typo, dan semua angka persis sama dengan Slide Presentasi Anggota 2.

### Titik Sinkronisasi (Fase 4)
- **Cross-check dua arah:** Kamu cek Slide Presentasi (terutama **Tabel 1 jobdesk anggota** & nama/NIM) buatan Anggota 2; Anggota 2 cek Poster buatanmu.

---

## Fase 5 — Anti-Plagiarisme, Pengemasan Arsip & Upload (Hari 6 / Sebelum Minggu ke-15)

### Daftar Tugas
- [ ] **5.1 Siapkan Surat Pernyataan Anti-Plagiarisme:**
  - *Petunjuk:* Isi identitas kelompok (nama, NIM, kelas, judul tugas), **tanda tangani sebagai Ketua Kelompok**, lalu simpan sebagai `Pernyataan_Anti_Plagiarisme.pdf`.
- [ ] **5.2 Kumpulkan seluruh berkas wajib ke satu folder baru yang bersih** (di luar folder repo `.git`):
  - [ ] `Pernyataan_Anti_Plagiarisme.pdf` (bertanda tangan ketua)
  - [ ] `Poster_Laporan_AI.pdf`
  - [ ] `Presentasi_Tugas_AI.pptx` (dari Anggota 2)
  - [ ] `data_train.csv` & `data_test.csv` (utuh, struktur asli tidak diubah)
  - [ ] `hasil_prediksi_test.csv` (prediksi terbaik Data Test)
  - [ ] Source code: `split_data.py`, `preprocess.py`, `train.py`, `test.py` (+ script eksperimen jika disertakan)
  - [ ] `model_bank.joblib`, `confusion_matrix.png`, `requirements.txt`, `README.md`
  - [ ] **Pastikan TIDAK ADA** folder/file sampah: `.git/`, `__pycache__/`, `venv/`, `.vscode/`, atau file `TODO_*.md` internal.
- [ ] **5.3 Kompres folder** (`.zip` / `.rar` / `.7z` / `.tar.gz`) dengan **format nama file WAJIB PERSIS**:
  ```text
  tugas.AI.Reg[A, B1, B2].Kelas.NIM1.NIM2.<ekstensi>
  ```
  *(Periksa ulang huruf besar/kecil, tanda titik, kode Reg, Kelas, dan urutan NIM1.NIM2 — salah format = tidak dinilai!)*
- [ ] **5.4 Minta Anggota 2 memeriksa isi & nama file arsip** (ekstrak di folder sementara untuk memastikan tidak corrupt).
- [ ] **5.5 Upload arsip ke `kuliahonline.widyatama.ac.id`** sebelum batas Minggu ke-15 dan simpan screenshot bukti upload.

### Kriteria Selesai (*Definition of Done*)
- Arsip sudah terunggah di `kuliahonline.widyatama.ac.id` dengan nama file sesuai aturan dan bukti upload sudah dibagikan ke Anggota 2.

---

## Fase 6 — Gladi Resik Demo & Tanya Jawab (Hari 7 / H-1 Presentasi)

### Daftar Tugas
- [ ] **6.1 Latihan demo eksekusi `test.py`** (tunjukkan hasil akurasi, precision, recall, isi `hasil_prediksi_test.csv`, dan `confusion_matrix.png`) dalam durasi 5–10 menit bersama Anggota 2.
- [ ] **6.2 Siapkan jawaban untuk pertanyaan dosen di area tanggung jawabmu:**
  - Mengapa dataset `bank-full.csv` memenuhi syarat tugas (45.211 baris > 5.000, 16 fitur > 10, digunakan utuh)?
  - Mengapa Accuracy tinggi (~90%) tetapi Recall kelas `yes` lebih rendah? (Hubungkan dengan *imbalanced class* 88,3% `no` vs 11,7% `yes`).
  - Bagaimana membaca angka TP, TN, FP, FN pada Confusion Matrix?
- [ ] **6.3 Latihan tanya jawab silang** dengan Anggota 2 supaya kamu juga paham alur `preprocess.py`, `train.py`, dan logika perhitungan manual.
