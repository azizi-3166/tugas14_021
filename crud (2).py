# Berisi fungsi Create, Read, Update, Delete
from utils import (muat_data, simpan_data, hitung_biaya, hitung_status,
                   tampilkan_tabel, tampilkan_daftar)


# Meminta input teks yang tidak boleh kosong
def input_teks(pesan):
    while True:
        teks = input(pesan).strip()
        if teks != "":
            return teks
        print("Input tidak boleh kosong.")


# Meminta lama pinjam berupa bilangan bulat minimal 1.
# Jika boleh_kosong True, ENTER akan menghasilkan None.
def input_lama_pinjam(pesan, boleh_kosong=False):
    while True:
        teks = input(pesan).strip()
        if teks == "" and boleh_kosong:
            return None
        try:
            lama_pinjam = int(teks)
            if lama_pinjam >= 1:
                return lama_pinjam
            print("Lama Pinjam minimal 1 hari.")
        except ValueError:
            print("Lama Pinjam harus berupa angka bulat.")


# Meminta konfirmasi y atau n
def konfirmasi(pesan):
    while True:
        jawaban = input(pesan + " (y/n): ").strip().lower()
        if jawaban == "y":
            return True
        if jawaban == "n":
            return False
        print("Ketik y atau n.")


# Meminta nomor data, mengembalikan posisi (index) di list
def pilih_nomor(jumlah_data):
    try:
        nomor = int(input("Pilih No data: "))
    except ValueError:
        print("No harus berupa angka.")
        return None

    if nomor < 1 or nomor > jumlah_data:
        print("No data tidak ditemukan.")
        return None
    return nomor - 1


# CREATE: menambah beberapa data peminjaman
def tambah_data():
    while True:
        print("\n--- Tambah Peminjaman (ketik 'selesai' untuk berhenti) ---")
        kode_buku = input_teks("Kode Buku   : ")
        if kode_buku.lower() == "selesai":
            break

        judul = input_teks("Judul Buku  : ")
        peminjam = input_teks("Peminjam    : ")
        lama_pinjam = input_lama_pinjam("Lama Pinjam : ")

        data_peminjaman = muat_data()
        data_peminjaman.append({
            "kode": kode_buku,
            "judul": judul,
            "peminjam": peminjam,
            "lama": lama_pinjam,
        })

        if simpan_data(data_peminjaman):
            print("Data tersimpan.")
            print("Total Biaya : Rp", hitung_biaya(lama_pinjam))
            print("Status      :", hitung_status(lama_pinjam))


# READ: menampilkan seluruh data dan ringkasan
def lihat_data():
    data_peminjaman = muat_data()
    if len(data_peminjaman) == 0:
        print("\nBelum ada data peminjaman. Silakan tambah data dulu.")
        return
    tampilkan_tabel(data_peminjaman)


# UPDATE: mengubah data berdasarkan No
def ubah_data():
    data_peminjaman = muat_data()
    if len(data_peminjaman) == 0:
        print("\nBelum ada data yang bisa diubah.")
        return

    tampilkan_daftar(data_peminjaman)
    posisi = pilih_nomor(len(data_peminjaman))
    if posisi is None:
        return

    data_lama = data_peminjaman[posisi]
    print("Tekan ENTER jika tidak ingin mengubah.")
    kode_baru = input("Kode Buku [" + data_lama["kode"] + "]: ").strip()
    judul_baru = input("Judul Buku [" + data_lama["judul"] + "]: ").strip()
    peminjam_baru = input("Peminjam [" + data_lama["peminjam"] + "]: ").strip()
    lama_baru = input_lama_pinjam(
        "Lama Pinjam [" + str(data_lama["lama"]) + "]: ", boleh_kosong=True)

    if not konfirmasi("Simpan perubahan?"):
        print("Perubahan dibatalkan.")
        return

    if kode_baru != "":
        data_lama["kode"] = kode_baru
    if judul_baru != "":
        data_lama["judul"] = judul_baru
    if peminjam_baru != "":
        data_lama["peminjam"] = peminjam_baru
    if lama_baru is not None:
        data_lama["lama"] = lama_baru

    if simpan_data(data_peminjaman):
        print("Data berhasil diubah.")


# DELETE: menghapus data berdasarkan No
def hapus_data():
    data_peminjaman = muat_data()
    if len(data_peminjaman) == 0:
        print("\nBelum ada data yang bisa dihapus.")
        return

    tampilkan_daftar(data_peminjaman)
    posisi = pilih_nomor(len(data_peminjaman))
    if posisi is None:
        return

    if not konfirmasi("Yakin hapus data ini?"):
        print("Penghapusan dibatalkan.")
        return

    # data di bawahnya otomatis bergeser, No dibuat ulang saat disimpan
    data_peminjaman.pop(posisi)
    if simpan_data(data_peminjaman):
        print("Data berhasil dihapus.")