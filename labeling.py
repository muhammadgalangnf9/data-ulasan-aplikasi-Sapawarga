import pandas as pd
import os

# ==========================================
# 1. KONFIGURASI
# ==========================================

INPUT_FILE = "dataset/hasil_validasi.csv"

OUTPUT_ANOTASI = "dataset/anotasi_ulasan.csv"
OUTPUT_FINAL = "dataset/dataset_final.csv"


# ==========================================
# 2. MEMBACA DATASET
# ==========================================

df = pd.read_csv(INPUT_FILE)

print("Memulai proses pelabelan...")

# Memastikan kolom tersedia
kolom_wajib = [
    "rating",
    "ulasan",
    "review_id",
    "status_validasi",
    "catatan_validasi"
]

for kolom in kolom_wajib:
    if kolom not in df.columns:
        raise ValueError(f"Kolom {kolom} tidak ditemukan!")


# ==========================================
# 3. MEMBERSIHKAN FORMAT RATING
# ==========================================

df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)


# ==========================================
# 4. FUNGSI PELABELAN SENTIMEN
# ==========================================

def tentukan_sentimen(rating):

    if pd.isna(rating):
        return None

    if rating in [1, 2]:
        return "Negatif"

    elif rating == 3:
        return "Netral"

    elif rating in [4, 5]:
        return "Positif"

    return None


df["label_sentimen"] = df["rating"].apply(
    tentukan_sentimen
)


# ==========================================
# 5. MENENTUKAN STATUS ANOTASI
# ==========================================

def tentukan_status_anotasi(row):

    if pd.isna(row["label_sentimen"]):
        return "Tidak Valid"

    if row["status_validasi"] == "Tidak Layak":
        return "Tidak Layak"

    if row["status_validasi"] == "Perlu Pemeriksaan":
        return "Perlu Anotasi"

    return "Lolos Pemeriksaan Awal"


df["status_anotasi"] = df.apply(
    tentukan_status_anotasi,
    axis=1
)


# ==========================================
# 6. KOLOM PEMERIKSAAN MANUAL
# ==========================================

# Kolom ini diisi setelah pemeriksaan manusia
df["keputusan_anotator"] = "Belum Diperiksa"

df["catatan_anotator"] = ""


# ==========================================
# 7. MENYIMPAN FILE ANOTASI
# ==========================================

os.makedirs("dataset", exist_ok=True)

df.to_csv(
    OUTPUT_ANOTASI,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 8. MEMBUAT RINGKASAN
# ==========================================

print("\n================================")
print("       HASIL PELABELAN")
print("================================")

print("Total data:", len(df))

print("\nDistribusi sentimen:")

print(
    df["label_sentimen"]
    .value_counts(dropna=False)
)

print("\nStatus anotasi:")

print(
    df["status_anotasi"]
    .value_counts()
)

print("\nFile anotasi tersimpan:")
print(OUTPUT_ANOTASI)

print("================================")
