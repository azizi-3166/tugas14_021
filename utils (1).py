# Modul fungsi bantuan: Excel, perhitungan, input, dan tabel
import os
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

NAMA_FILE = "peminjaman_buku.xlsx"
TARIF_PER_HARI = 2000
BATAS_HARI = 7
HEADER = ["No", "Kode Buku", "Judul Buku", "Peminjam",
          "Lama Pinjam", "Total Biaya", "Status"]


# Membaca data dari Excel menjadi list (file belum ada = list kosong)
def baca_data():
    daftar_data = []

    if not os.path.exists(NAMA_FILE):
        return daftar_data

    workbook = load_workbook(NAMA_FILE)
    sheet = workbook.active

    # Data mulai dari baris 2 dan berhenti saat bertemu baris kosong
    nomor_baris = 2
    while sheet.cell(row=nomor_baris, column=1).value is not None:
        baris = []
        for kolom in range(1, 8):
            baris.append(sheet.cell(row=nomor_baris, column=kolom).value)
        daftar_data.append(baris)
        nomor_baris += 1

    return daftar_data


# Menghitung total biaya, rata-rata lama pinjam, dan jumlah terlambat
def hitung_ringkasan(daftar_data):
    total_biaya = 0
    total_hari = 0
    jumlah_terlambat = 0

    for baris in daftar_data:
        total_hari += baris[4]
        total_biaya += baris[5]
        if baris[6] == "TERLAMBAT":
            jumlah_terlambat += 1

    rata_rata = 0
    if len(daftar_data) > 0:
        rata_rata = round(total_hari / len(daftar_data), 2)

    return total_biaya, rata_rata, jumlah_terlambat


# Menyimpan semua data beserta ringkasan dan styling ke Excel
def simpan_data(daftar_data):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Peminjaman"

    garis = Side(style="thin")
    border_tipis = Border(left=garis, right=garis, top=garis, bottom=garis)

    # Header
    sheet.append(HEADER)
    for sel in sheet[1]:
        sel.font = Font(bold=True, color="0000FF")
        sel.fill = PatternFill(fill_type="solid", start_color="FFFF00")
        sel.alignment = Alignment(horizontal="center", vertical="center")
        sel.border = border_tipis

    # Data
    for baris in daftar_data:
        sheet.append(baris)
        nomor_baris = sheet.max_row
        for kolom in range(1, 8):
            sheet.cell(row=nomor_baris, column=kolom).border = border_tipis
        sheet.cell(row=nomor_baris, column=6).number_format = '"Rp"#,##0'

    # Ringkasan (diberi jarak 1 baris kosong setelah data)
    total_biaya, rata_rata, jumlah_terlambat = hitung_ringkasan(daftar_data)
    ringkasan = [
        ["Total Biaya Peminjaman", total_biaya, '"Rp"#,##0'],
        ["Rata-rata Lama Pinjam", rata_rata, "0.00"],
        ["Jumlah Peminjaman Terlambat", jumlah_terlambat, "0"],
    ]

    nomor_baris = len(daftar_data) + 3
    for label, nilai, format_angka in ringkasan:
        sheet.cell(row=nomor_baris, column=1, value=label)
        sheet.cell(row=nomor_baris, column=6, value=nilai)
        sheet.cell(row=nomor_baris, column=6).number_format = format_angka
        for kolom in range(1, 7):
            sheet.cell(row=nomor_baris, column=kolom).border = border_tipis
        # Gabungkan kolom A sampai E agar label terbaca
        sheet.merge_cells(start_row=nomor_baris, start_column=1,
                          end_row=nomor_baris, end_column=5)
        nomor_baris += 1

    # Ukuran kolom, tinggi header, dan freeze panes
    lebar_kolom = {"A": 5, "B": 15, "C": 30, "D": 20,
                   "E": 15, "F": 15, "G": 18}
    for huruf, lebar in lebar_kolom.items():
        sheet.column_dimensions[huruf].width = lebar
    sheet.row_dimensions[1].height = 25
    sheet.freeze_panes = "A2"

    try:
        workbook.save(NAMA_FILE)
        return True
    except PermissionError:
        print("Gagal menyimpan! Tutup dulu file", NAMA_FILE, "di Excel.")
        return False


# Menghitung total biaya sewa
def hitung_biaya(lama_pinjam):
    return lama_pinjam * TARIF_PER_HARI


# Menentukan status keterlambatan
def cek_status(lama_pinjam):
    if lama_pinjam > BATAS_HARI:
        return "TERLAMBAT"
    else:
        return "TEPAT WAKTU"


# Meminta input teks yang tidak boleh kosong
def input_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks != "":
            return teks
        print("Input tidak boleh kosong!")


# Meminta lama pinjam (bilangan bulat >= 1).
# Jika boleh_kosong True, tekan ENTER menghasilkan None
def input_lama_pinjam(pesan, boleh_kosong=False):
    while True:
        teks = input(pesan).strip()
        if teks == "" and boleh_kosong:
            return None
        try:
            lama_pinjam = int(teks)
            if lama_pinjam >= 1:
                return lama_pinjam
            print("Lama pinjam minimal 1 hari!")
        except ValueError:
            print("Error: lama pinjam harus berupa angka bulat!")


# Mencetak tabel dengan border + - |
def cetak_tabel(daftar_data):
    # Cari lebar tiap kolom dari teks yang paling panjang
    lebar_kolom = []
    for kolom in range(7):
        lebar = len(HEADER[kolom])
        for baris in daftar_data:
            if len(str(baris[kolom])) > lebar:
                lebar = len(str(baris[kolom]))
        lebar_kolom.append(lebar)

    garis = "+"
    for lebar in lebar_kolom:
        garis += "-" * (lebar + 2) + "+"

    print(garis)
    for baris in [HEADER] + daftar_data:
        teks_baris = "|"
        for kolom in range(7):
            teks_baris += " " + str(baris[kolom]).ljust(lebar_kolom[kolom]) + " |"
        print(teks_baris)
        print(garis)


# Meminta konfirmasi y/n
def konfirmasi(pesan):
    while True:
        jawaban = input(pesan + " (y/n): ").strip().lower()
        if jawaban == "y":
            return True
        if jawaban == "n":
            return False
        print("Ketik y atau n saja!")
