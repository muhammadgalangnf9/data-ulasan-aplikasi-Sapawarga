import pandas as pd

FILE_INPUT = "dataset/anotasi_ulasan.csv"

df = pd.read_csv(
    FILE_INPUT,
    sep=";",
    encoding="utf-8-sig"
)

# Membersihkan nilai keputusan
df["keputusan_anotator"] = (
    df["keputusan_anotator"]
    .fillna("")
    .astype(str)
    .str.strip()
)

# Memisahkan data berdasarkan keputusan
data_final = df[
    df["keputusan_anotator"] == "Pertahankan"
].copy()

data_perlu_cek = df[
    df["keputusan_anotator"] == "Perlu Cek"
].copy()

data_lain = df[
    ~df["keputusan_anotator"].isin(
        ["Pertahankan", "Perlu Cek"]
    )
].copy()

# Menyimpan hasil dengan delimiter titik koma
data_final.to_csv(
    "dataset/dataset_final.csv",
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

data_perlu_cek.to_csv(
    "dataset/data_perlu_cek.csv",
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

# Distribusi sentimen
print("\n======================================")
print("       HASIL FINALISASI DATASET")
print("======================================")

print(f"Total anotasi       : {len(df)}")
print(f"Data dipertahankan  : {len(data_final)}")
print(f"Data perlu diperiksa: {len(data_perlu_cek)}")
print(f"Data keputusan lain : {len(data_lain)}")

print("\nDistribusi sentimen data final:")

print(
    data_final["label_sentimen"]
    .fillna("KOSONG")
    .value_counts()
)

print("\nData dengan label kosong:")
print(data_final["label_sentimen"].isna().sum())

print("\nFile berhasil disimpan:")
print("- dataset/dataset_final.csv")
print("- dataset/data_perlu_cek.csv")
