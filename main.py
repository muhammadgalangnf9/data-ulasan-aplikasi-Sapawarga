from google_play_scraper import Sort, reviews
import pandas as pd
import os

# Identitas aplikasi
APP_ID = "com.sapawarga.jds"

# Jumlah ulasan yang ingin diambil
JUMLAH_ULASAN = 5000

print("Memulai scraping ulasan...")

# Mengambil ulasan dari Google Play Store
hasil, token = reviews(
    APP_ID,
    lang="id",
    country="id",
    sort=Sort.NEWEST,
    count=JUMLAH_ULASAN
)

# Mengubah hasil menjadi DataFrame
df = pd.DataFrame(hasil)

# Memilih kolom yang diperlukan
df = df[[
    "userName",
    "score",
    "content",
    "at",
    "thumbsUpCount",
    "reviewId"
]]

# Mengganti nama kolom
df.columns = [
    "username",
    "rating",
    "ulasan",
    "tanggal",
    "jumlah_like",
    "review_id"
]

# Membuat folder dataset
os.makedirs("dataset", exist_ok=True)

# Menyimpan dataset ke CSV
df.to_csv(
    "dataset/ulasan_aplikasi.csv",
    index=False,
    encoding="utf-8-sig"
)

print(f"Scraping selesai!")
print(f"Jumlah data: {len(df)}")
print("File tersimpan di dataset/ulasan_aplikasi.csv")
