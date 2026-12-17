# Contoh Perhitungan Manual Logistic Regression (Input → Output)

Dokumen ini menyajikan contoh perhitungan manual lengkap dari data mentah sampai keputusan kelas akhir menggunakan parameter asli dari model terlatih `model_bank.joblib` (split **75:25**, `LogisticRegression` default).

Semua angka dapat diverifikasi ulang kapan saja dengan menjalankan:
```bash
python experiments/verifikasi_hitung_manual.py
```

---

## 1. Data Sampel yang Dipilih

Sampel diambil dari **`data_test.csv` baris ke-21 (`index = 20`)** dengan label aktual **`y = yes (1)`**:

| Fitur Numerik | Nilai (`x`) | Fitur Kategorikal | Nilai |
| :--- | ---: | :--- | :--- |
| `age` | `29` | `job` | `management` |
| `balance` | `874` | `marital` | `single` |
| `day` | `16` | `education` | `tertiary` |
| `duration` | `152` | `default` | `no` |
| `campaign` | `1` | `housing` | `yes` |
| `pdays` | `103` | `loan` | `no` |
| `previous` | `1` | `contact` | `cellular` |
| | | `month` | `sep` |
| | | `poutcome` | `success` |

---

## 2. Langkah 1 — Standardisasi Fitur Numerik (`StandardScaler`)

Setiap fitur numerik distandardisasi menggunakan rata-rata ($\mu_j$) dan standar deviasi ($\sigma_j$) yang dipelajari dari **Data Train**:

$$x'_j = \frac{x_j - \mu_j}{\sigma_j}$$

Kemudian dikalikan dengan bobot ($w_j$) masing-masing dari `LogisticRegression`:

| Fitur | Nilai ($x_j$) | Mean ($\mu_j$) | Std ($\sigma_j$) | Hasil ($x'_j$) | Bobot ($w_j$) | Kontribusi ($w_j \cdot x'_j$) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `age` | 29 | 40.9080 | 10.6202 | -1.121257 | -0.006822 | +0.007649 |
| `balance` | 874 | 1362.4577 | 3052.1315 | -0.160038 | +0.055625 | -0.008902 |
| `day` | 16 | 15.8252 | 8.3389 | +0.020958 | +0.087499 | +0.001834 |
| `duration` | 152 | 258.4730 | 258.9325 | -0.411200 | +1.099611 | -0.452160 |
| `campaign` | 1 | 2.7596 | 3.0940 | -0.568697 | -0.268874 | +0.152908 |
| `pdays` | 103 | 40.0250 | 100.0165 | +0.629646 | +0.026040 | +0.016396 |
| `previous` | 1 | 0.5826 | 2.4458 | +0.170642 | +0.025654 | +0.004378 |
| **Total Numerik** | | | | | | **-0.277898** |

---

## 3. Langkah 2 — Pengkodean Fitur Kategorikal (`OneHotEncoder`)

Setiap kolom kategori yang cocok dengan nilai sampel diberi nilai **`1`**, sedangkan seluruh kategori lainnya bernilai **`0`** (sehingga kontribusinya $w \cdot 0 = 0$):

| Fitur | Kategori Aktif | Nilai ($x_{\text{ohe}}$) | Bobot ($w_k$) | Kontribusi ($w_k \cdot 1$) |
| :--- | :--- | ---: | ---: | ---: |
| `job` | `management` | 1 | -0.023498 | -0.023498 |
| `marital` | `single` | 1 | -0.058894 | -0.058894 |
| `education` | `tertiary` | 1 | +0.034413 | +0.034413 |
| `default` | `no` | 1 | -0.257871 | -0.257871 |
| `housing` | `yes` | 1 | -0.597423 | -0.597423 |
| `loan` | `no` | 1 | -0.048304 | -0.048304 |
| `contact` | `cellular` | 1 | +0.405294 | +0.405294 |
| `month` | `sep` | 1 | +0.811404 | +0.811404 |
| `poutcome` | `success` | 1 | +1.541766 | +1.541766 |
| **Total Kategorikal** | | | | **+1.806888** |

---

## 4. Langkah 3 — Kombinasi Linear ($z$)

Jumlahkan seluruh kontribusi fitur dengan nilai *intercept* / bias ($b = -0.566826$):

$$z = \sum (w_i \cdot x'_i) + b$$

$$z = (-0.277898) + 1.806888 + (-0.566826) = +0.962164$$

---

## 5. Langkah 4 — Fungsi Sigmoid ($\sigma(z)$)

Ubah nilai $z$ menjadi probabilitas kelas `yes (1)` menggunakan fungsi sigmoid:

$$\sigma(z) = \frac{1}{1 + e^{-z}} = \frac{1}{1 + e^{-0.962164}} = \frac{1}{1 + 0.382065} = 0.723555 \approx 72{,}36\%$$

---

## 6. Langkah 5 — Keputusan Kelas Akhir & Verifikasi

Aturan keputusan (*threshold* = `0.5`):
- Jika $\sigma(z) \ge 0.5$ → prediksi **`yes (1)`**
- Jika $\sigma(z) < 0.5$ → prediksi **`no (0)`**

Karena $\sigma(z) = 0.723555 \ge 0.5$, maka hasil prediksi akhir adalah **`yes (1)`**.

### Perbandingan dengan Output `model_bank.joblib`

| Metode | Probabilitas Kelas `yes (1)` | Prediksi Kelas | Label Aktual (`data_test.csv`) |
| :--- | ---: | :---: | :---: |
| **Perhitungan Manual** | `0.723555` (`72,36%`) | `yes (1)` | `yes (1)` |
| **`model_bank.joblib`** | `0.723555` (`72,36%`) | `yes (1)` | `yes (1)` |
| **Selisih Absolut** | `0.00e+00` (**Identik 100%**) | **Cocok** | **Benar (True Positive)** |

---

## Ringkasan Poin untuk Slide Presentasi

- **Sampel:** `data_test.csv` baris ke-21 (`index=20`), nasabah usia 29 thn, `management`, `poutcome=success`, `month=sep`, `contact=cellular`, `duration=152` dtk (`y=yes`).
- **Langkah 1 (Numerik):** Total $\sum w_j x'_j = -0{,}2779$ (`duration` sedikit di bawah rata-rata, tapi `campaign=1` memberi kontribusi positif `+0,1529`).
- **Langkah 2 (Kategorikal):** Total $\sum w_k x_k = +1{,}8069$ (pendorong terbesar: `poutcome=success` `+1,5418`, `month=sep` `+0,8114`, `contact=cellular` `+0,4053`).
- **Langkah 3 (Linear):** $z = -0{,}2779 + 1{,}8069 - 0{,}5668 = +0{,}9622$.
- **Langkah 4 (Sigmoid):** $\sigma(0{,}9622) = \frac{1}{1 + e^{-0{,}9622}} = 0{,}7236$ (**72,36%**).
- **Langkah 5 (Keputusan):** Karena $0{,}7236 \ge 0{,}5$ → prediksi **`yes (1)`** (cocok 100% dengan `model_bank.joblib` dan label aktual).
