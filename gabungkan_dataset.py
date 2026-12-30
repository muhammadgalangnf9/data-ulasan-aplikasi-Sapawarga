import pandas as pd
import os

# ==========================================
# 1. DAFTAR FILE CSV
# ==========================================

file_layak = "dataset/dataset_final.csv"
file_perlu_cek = "dataset/data_perlu_cek.csv"
file_tidak_layak = "dataset/data_tidak_layak.csv"

# ==========================================
# 2. MEMBACA SEMUA FILE CSV
# ==========================================

layak = pd.read_csv(
    file_layak,
    sep=";",
    encoding="utf-8-sig"
)

perlu_cek = pd.read_csv(
    file_perlu_cek,
    sep=";",
    encoding="utf-8-sig"
)

tidak_layak = pd.read_csv(
    file_tidak_layak,
    sep=";",
    encoding="utf-8-sig"
)

# ==========================================
# 3. MENGGABUNGKAN KE SATU FILE EXCEL
# ==========================================

output = "dataset/rekap_dataset_ulasan.xlsx"

with pd.ExcelWriter(output, engine="openpyxl") as writer:

    layak.to_excel(
        writer,
        sheet_name="Layak",
        index=False
    )

    perlu_cek.to_excel(
        writer,
        sheet_name="Perlu Cek",
        index=False
    )

    tidak_layak.to_excel(
        writer,
        sheet_name="Tidak Layak",
        index=False
    )

    # ======================================
    # 4. MERAPIKAN SETIAP SHEET
    # ======================================

    for sheet in writer.sheets.values():

        # Mengunci baris judul
        sheet.freeze_panes = "A2"

        # Mengaktifkan filter
        sheet.auto_filter.ref = sheet.dimensions

        # Menyesuaikan lebar kolom
        for column in sheet.columns:

            max_length = 0
            column_letter = column[0].column_letter

            for cell in column:
                if cell.value is not None:
                    max_length = max(
                        max_length,
                        len(str(cell.value))
                    )

            sheet.column_dimensions[column_letter].width = min(
                max_length + 3,
                50
            )

# ==========================================
# 5. MENAMPILKAN HASIL
# ==========================================

print("=" * 45)
print("       REKAP DATASET BERHASIL")
print("=" * 45)

print(f"Data Layak       : {len(layak)}")
print(f"Data Perlu Cek   : {len(perlu_cek)}")
print(f"Data Tidak Layak : {len(tidak_layak)}")

print(f"\nTotal Data       : {len(layak) + len(perlu_cek) + len(tidak_layak)}")

print(f"\nFile Excel dibuat: {output}")
