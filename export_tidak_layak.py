import pandas as pd

# =====================================
# 1. MEMBACA DATA HASIL VALIDASI
# =====================================

file_input = "dataset/anotasi_ulasan.csv"

df = pd.read_csv(
    file_input,
    sep=";",
    encoding="utf-8-sig"
)

# =====================================
# 2. FILTER DATA TIDAK LAYAK
# =====================================

data_tidak_layak = df[
    df["status_validasi"]
    .fillna("")
    .astype(str)
    .str.strip()
    .str.lower() == "tidak layak"
].copy()

# =====================================
# 3. MENYIMPAN KE CSV BARU
# =====================================

file_output = "dataset/data_tidak_layak.csv"

data_tidak_layak.to_csv(
    file_output,
    sep=";",
    index=False,
    encoding="utf-8-sig"
)

# =====================================
# 4. MENAMPILKAN HASIL
# =====================================

print("=" * 45)
print("       EXPORT DATA TIDAK LAYAK")
print("=" * 45)

print(f"Total data awal  : {len(df)}")
print(f"Data tidak layak : {len(data_tidak_layak)}")

print(f"\nFile berhasil dibuat: {file_output}")
print("\nProses selesai!")
