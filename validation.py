import pandas as pd
import re
import os

# ==========================================
# 1. KONFIGURASI
# ==========================================

INPUT_FILE = "dataset/ulasan_aplikasi.csv"
OUTPUT_FILE = "dataset/hasil_validasi.csv"

# Kata/frasa positif
kata_positif = [
    "bagus",
    "baik",
    "mantap",
    "keren",
    "membantu",
    "bermanfaat",
    "memuaskan",
    "mudah digunakan",
    "sangat bagus",
    "sangat membantu",
    "sangat baik",
    "sangat berguna",
    "lancar"
]

# Kata/frasa negatif
kata_negatif = [
    "error",
    "gagal",
    "rusak",
    "lemot",
    "susah",
    "sulit",
    "tidak bisa",
    "tidak dapat",
    "tidak berfungsi",
    "kecewa",
    "buruk",
    "ribet",
    "lambat",
    "gangguan",
    "bermasalah",
    "susah login"
]

# Pola indikasi sarkasme
pola_sarkasme = [
    r"bagus banget.*(error|gagal|rusak|lemot)",
    r"hebat sekali.*(error|gagal|rusak)",
    r"mantap.*(error|gagal|tidak bisa)",
    r"terima kasih.*(susah|sulit|error)",
    r"luar biasa.*(error|gagal|rusak)",
    r"bagus sekali.*(error|gagal|tidak bisa)"
]


# ==========================================
# 2. MEMBACA DATASET
# ==========================================

df = pd.read_csv(INPUT_FILE)

# Memastikan kolom tersedia
kolom_wajib = ["rating", "ulasan", "review_id"]

for kolom in kolom_wajib:
    if kolom not in df.columns:
        raise ValueError(f"Kolom {kolom} tidak ditemukan!")

# Menyiapkan kolom hasil
df["status_validasi"] = "Layak"
df["catatan_validasi"] = ""


# ==========================================
# 3. NORMALISASI TEKS UNTUK PEMERIKSAAN
# ==========================================

def normalisasi_teks(teks):

    if pd.isna(teks):
        return ""

    teks = str(teks).lower().strip()

    # Menghapus tanda baca berlebihan
    teks = re.sub(r"[^\w\s]", " ", teks)

    # Menghapus spasi berulang
    teks = re.sub(r"\s+", " ", teks)

    return teks.strip()


df["teks_normalisasi"] = df["ulasan"].apply(
    normalisasi_teks
)


# ==========================================
# 4. FUNGSI PEMERIKSAAN SENTIMEN SEDERHANA
# ==========================================

def cek_kata(teks, daftar_kata):

    hasil = []

    for kata in daftar_kata:

        pola = r"(?<!\w)" + re.escape(kata) + r"(?!\w)"

        if re.search(pola, teks):
            hasil.append(kata)

    return hasil


# ==========================================
# 5. PEMERIKSAAN KELAYAKAN
# ==========================================

for index, row in df.iterrows():

    ulasan_asli = row["ulasan"]

    ulasan = str(ulasan_asli).lower().strip()

    rating = pd.to_numeric(
        row["rating"],
        errors="coerce"
    )

    catatan = []

    # --------------------------------------
    # A. PEMERIKSAAN TEKS KOSONG
    # --------------------------------------

    if pd.isna(ulasan_asli) or ulasan in ["", "nan"]:

        catatan.append("Ulasan kosong")

        df.at[index, "status_validasi"] = "Tidak Layak"

    # --------------------------------------
    # B. PEMERIKSAAN SIMBOL DAN ANGKA
    # --------------------------------------

    elif not re.search(r"[a-zA-Z]", ulasan):

        catatan.append("Tidak mengandung huruf")

        df.at[index, "status_validasi"] = "Tidak Layak"

    else:

        # ----------------------------------
        # C. PEMERIKSAAN RATING
        # ----------------------------------

        if pd.isna(rating) or rating not in [1, 2, 3, 4, 5]:

            catatan.append("Rating tidak valid")

            df.at[index, "status_validasi"] = "Tidak Layak"

        # ----------------------------------
        # D. PEMERIKSAAN SARKASME
        # ----------------------------------

        for pola in pola_sarkasme:

            if re.search(pola, ulasan):

                catatan.append("Indikasi sarkasme")
                break

        # ----------------------------------
        # E. PEMERIKSAAN KATA POSITIF/NEGATIF
        # ----------------------------------

        positif = cek_kata(
            ulasan,
            kata_positif
        )

        negatif = cek_kata(
            ulasan,
            kata_negatif
        )

        # Jika mengandung keduanya
        if positif and negatif:

            catatan.append(
                "Mengandung unsur positif dan negatif"
            )

        # ----------------------------------
        # F. KETIDAKSESUAIAN RATING
        # ----------------------------------

        elif rating >= 4 and negatif:

            catatan.append(
                "Rating tinggi dengan indikasi keluhan"
            )

        elif rating <= 2 and positif:

            catatan.append(
                "Rating rendah dengan indikasi pujian"
            )


    # --------------------------------------
    # G. SIMPAN CATATAN PEMERIKSAAN
    # --------------------------------------

    if catatan:

        df.at[index, "catatan_validasi"] = "; ".join(
            catatan
        )

        if df.at[index, "status_validasi"] != "Tidak Layak":

            df.at[index, "status_validasi"] = (
                "Perlu Pemeriksaan"
            )


# ==========================================
# 6. PEMERIKSAAN DUPLIKASI TEKS
# ==========================================

# Menghitung frekuensi teks yang sama
frekuensi_teks = df["teks_normalisasi"].value_counts()

df["jumlah_teks_sama"] = (
    df["teks_normalisasi"].map(frekuensi_teks)
)

# Menandai teks yang muncul lebih dari sekali
mask_duplikat = (
    df["teks_normalisasi"].ne("")
    & df["teks_normalisasi"].duplicated(keep=False)
)

# Menambahkan catatan duplikasi
df.loc[mask_duplikat, "catatan_validasi"] = (
    df.loc[mask_duplikat, "catatan_validasi"]
    .apply(
        lambda x: (
            x + "; " if x else ""
        ) + "Teks duplikat"
    )
)

# Duplikasi dengan rating berbeda perlu diperiksa
rating_per_teks = (
    df[mask_duplikat]
    .groupby("teks_normalisasi")["rating"]
    .nunique()
)

teks_beda_rating = rating_per_teks[
    rating_per_teks > 1
].index

mask_beda_rating = (
    df["teks_normalisasi"].isin(teks_beda_rating)
)

df.loc[
    mask_beda_rating & (df["status_validasi"] == "Layak"),
    "status_validasi"
] = "Perlu Pemeriksaan"

df.loc[
    mask_beda_rating,
    "catatan_validasi"
] = df.loc[
    mask_beda_rating,
    "catatan_validasi"
].apply(
    lambda x: x + "; " + "Teks sama dengan rating berbeda"
)


# ==========================================
# 7. MENYIMPAN HASIL
# ==========================================

os.makedirs("dataset", exist_ok=True)

# Menghapus kolom sementara
hasil = df.drop(
    columns=["teks_normalisasi"]
)

hasil.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)


# ==========================================
# 8. LAPORAN HASIL VALIDASI
# ==========================================

total = len(hasil)

layak = (
    hasil["status_validasi"] == "Layak"
).sum()

perlu = (
    hasil["status_validasi"] == "Perlu Pemeriksaan"
).sum()

tidak_layak = (
    hasil["status_validasi"] == "Tidak Layak"
).sum()

print("\n================================")
print("       HASIL VALIDASI DATASET")
print("================================")

print("Total ulasan       :", total)
print("Layak              :", layak)
print("Perlu pemeriksaan  :", perlu)
print("Tidak layak        :", tidak_layak)

print("\nPersentase kelayakan:")

if total > 0:
    print(f"Layak             : {layak / total * 100:.2f}%")
    print(f"Perlu pemeriksaan : {perlu / total * 100:.2f}%")
    print(f"Tidak layak       : {tidak_layak / total * 100:.2f}%")

print("\nJumlah catatan pemeriksaan:")

print(
    hasil.loc[
        hasil["catatan_validasi"] != "",
        "catatan_validasi"
    ].str.split("; ").explode().value_counts()
)

print("\nFile berhasil disimpan:")
print(OUTPUT_FILE)

print("================================")
