# Scraping dan Validasi Ulasan Aplikasi Sapawarga

Proyek ini merupakan implementasi pengambilan (*scraping*), validasi, dan pelabelan sentimen ulasan pengguna aplikasi **Sapawarga (Jabar Super Apps)** yang tersedia di Google Play Store.

Proyek dibuat menggunakan Python dengan bantuan library `google-play-scraper` dan `pandas`.

Tujuan proyek ini adalah menghasilkan dataset ulasan yang sudah melalui proses validasi dan pelabelan sentimen berdasarkan rating pengguna. Dataset tersebut selanjutnya dapat digunakan untuk penelitian analisis sentimen menggunakan algoritma Machine Learning, khususnya XGBoost.

## 1. Fitur

Beberapa proses yang tersedia dalam proyek ini:

- Scraping ulasan aplikasi Sapawarga dari Google Play Store.
- Validasi kualitas data ulasan.
- Identifikasi ulasan kosong, duplikat, dan ulasan yang perlu diperiksa.
- Pelabelan sentimen berdasarkan rating pengguna.
- Pemisahan dataset berdasarkan status kelayakan.
- Ekspor hasil dataset ke format CSV dan Excel.

## 2. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman |
| Google Play Scraper | Mengambil ulasan Google Play Store |
| Pandas | Pengolahan dan analisis dataset |
| OpenPyXL | Ekspor dataset ke Excel |
| VS Code | Editor kode |

## 3. Struktur Folder

```text
scraping-playstore/
│
├── dataset/
│   ├── ulasan_aplikasi.csv
│   ├── hasil_validasi.csv
│   ├── anotasi_ulasan.csv
│   ├── dataset_final.csv
│   ├── data_perlu_cek.csv
│   ├── data_tidak_layak.csv
│   └── rekap_dataset_ulasan.xlsx
│
├── main.py
├── validation.py
├── labeling.py
├── finalize.py
├── export_tidak_layak.py
├── gabungkan_dataset.py
├── requirements.txt
├── .gitignore
└── README.md
```

**Keterangan file Python:**

| File | Fungsi |
|---|---|
| `main.py` | Mengambil ulasan dari Google Play Store |
| `validation.py` | Melakukan validasi kualitas ulasan |
| `labeling.py` | Memberikan label sentimen berdasarkan rating |
| `finalize.py` | Memisahkan dataset berdasarkan hasil validasi |
| `export_tidak_layak.py` | Mengekspor data yang tidak layak |
| `gabungkan_dataset.py` | Menggabungkan hasil pemisahan ke satu file Excel |

## 4. Persyaratan Sistem

Sebelum menjalankan proyek, pastikan perangkat sudah memiliki:

- Python 3.10 atau versi yang lebih baru.
- Git.
- Visual Studio Code (opsional, bisa menggunakan editor lain).
- Koneksi internet.

## 5. Instalasi

### A. Clone Repository

Buka terminal atau PowerShell, kemudian jalankan:

```bash
git clone https://github.com/muhammadgalangnf9/data-ulasan-aplikasi-Sapawarga.git
```

Masuk ke folder proyek:

```bash
cd data-ulasan-aplikasi-Sapawarga
```

### B. Membuat Virtual Environment

Buat lingkungan Python terpisah agar library proyek tidak bercampur dengan instalasi Python lainnya.

```bash
python -m venv venv
```

Aktifkan virtual environment pada Windows:

```powershell
venv\Scripts\activate
```

### C. Menginstal Library

Pastikan virtual environment sudah aktif, kemudian jalankan:

```bash
pip install -r requirements.txt
```

Tunggu sampai seluruh library selesai diinstal.

## 6. Menjalankan Program

Jalankan program sesuai urutan berikut.

### Tahap 1 — Scraping Ulasan

```bash
python main.py
```

Program akan mengambil ulasan dari aplikasi Sapawarga di Google Play Store.

Hasil scraping disimpan dalam:

```text
dataset/ulasan_aplikasi.csv
```

### Tahap 2 — Validasi Data

```bash
python validation.py
```

Tahap ini melakukan pemeriksaan kualitas data, seperti:

- Ulasan kosong atau tidak mengandung huruf.
- Ulasan duplikat.
- Teks yang sama dengan rating berbeda.
- Indikasi ketidaksesuaian antara rating dan isi ulasan.
- Indikasi sentimen campuran dan sarkasme.

Hasil validasi disimpan dalam:

```text
dataset/hasil_validasi.csv
```

### Tahap 3 — Pelabelan Sentimen

```bash
python labeling.py
```

Pelabelan sentimen dilakukan berdasarkan rating pengguna dengan ketentuan:

| Rating | Label Sentimen |
|---|---|
| 1–2 | Negatif |
| 3 | Netral |
| 4–5 | Positif |

Hasil pelabelan disimpan dalam:

```text
dataset/anotasi_ulasan.csv
```

### Tahap 4 — Pemisahan Dataset

```bash
python finalize.py
```

Tahap ini memisahkan data berdasarkan status validasi menjadi dua file CSV:

- **Layak:** disimpan sebagai
```text
dataset/dataset_final.csv
```
  dan digunakan sebagai dataset penelitian.
  
- **Perlu Pemeriksaan:** disimpan sebagai
```text
dataset/data_perlu_cek.csv
```
dan tidak digunakan dalam pemodelan.

Data dengan status **Tidak Layak** akan diproses secara terpisah pada Tahap 5.

Data yang tidak digunakan dalam pemodelan tetap disimpan sebagai arsip untuk dokumentasi dan evaluasi.

### Tahap 5 — Ekspor Data Tidak Layak

```bash
python export_tidak_layak.py
```

Hasilnya disimpan dalam:

```text
dataset/data_tidak_layak.csv
```

### Tahap 6 — Menggabungkan Hasil ke Excel

```bash
python gabungkan_dataset.py
```

Program menghasilkan satu file Excel dengan tiga sheet:

1. Layak
2. Perlu Cek
3. Tidak Layak

File hasilnya:

```text
dataset/rekap_dataset_ulasan.xlsx
```

## 7. Aturan Pelabelan Sentimen

Penelitian ini menggunakan pendekatan pelabelan berdasarkan rating (*rating-based labeling*).

Label sentimen ditentukan langsung dari rating yang diberikan pengguna di Google Play Store, bukan dari interpretasi teks ulasan.

Contohnya:

| Rating | Contoh Ulasan | Label |
|---|---|---|
| 1 | Aplikasi sering error | Negatif |
| 2 | Masih banyak kekurangan | Negatif |
| 3 | Biasa saja | Netral |
| 4 | Aplikasi cukup membantu | Positif |
| 5 | Sangat bagus dan bermanfaat | Positif |

Perlu diperhatikan bahwa rating dan isi teks ulasan terkadang tidak selalu menunjukkan sentimen yang sama. Oleh karena itu, validasi kualitas data dilakukan secara terpisah dari penentuan label.

## 8. Hasil Dataset

Pada proses pengujian awal, proyek ini berhasil mengambil sebanyak 5.000 ulasan.

Hasil validasi awal:

| Status | Jumlah | Persentase |
|---|---:|---:|
| Layak | 4.139 | 82,78% |
| Perlu Pemeriksaan | 835 | 16,70% |
| Tidak Layak | 26 | 0,52% |
| **Total** | **5.000** | **100%** |

Dari hasil tersebut, sebanyak 4.139 ulasan digunakan sebagai dataset yang lolos pemeriksaan awal. Data lainnya tetap disimpan sebagai arsip dan tidak digunakan dalam pemodelan.

*Catatan: Jumlah di atas merupakan hasil pengujian awal. Jumlah data dapat berubah apabila proses scraping dijalankan kembali.*

## 9. Catatan Penggunaan

- Pastikan koneksi internet tersedia saat melakukan scraping.
- Jumlah ulasan yang diperoleh dapat berubah mengikuti ketersediaan ulasan di Google Play Store.
- Jangan mengubah urutan proses tanpa memahami ketergantungan antarfile.
- Simpan salinan dataset asli sebelum melakukan perubahan.
- Dataset yang digunakan untuk penelitian harus melalui pemeriksaan kembali.
- Perhatikan ketentuan penggunaan dan kebijakan Google Play Store saat mengambil serta menggunakan data.

## 10. Repository

GitHub Repository:

https://github.com/muhammadgalangnf9/data-ulasan-aplikasi-Sapawarga

---

**Pengembangan Proyek**

Proyek ini dikembangkan untuk mendukung penelitian analisis sentimen ulasan pengguna aplikasi Sapawarga menggunakan pendekatan Machine Learning.
