# Modul berisi fitur Create, Read, Update, Delete
from utils import (baca_data, simpan_data, hitung_ringkasan, hitung_biaya,
                   cek_status, input_teks, input_lama_pinjam, cetak_tabel,
                   konfirmasi)


# Fitur Create: menambah data peminjaman
def tambah_peminjaman():
    print("\n--- TAMBAH PEMINJAMAN ---")
    print('Ketik "selesai" pada Kode Buku untuk berhenti.')

    while True:
        kode_buku = input_teks("\nKode Buku   : ")
        if kode_buku.lower() == "selesai":
            break

        judul_buku = input_teks("Judul Buku  : ")
        peminjam = input_teks("Peminjam    : ")
        lama_pinjam = input_lama_pinjam("Lama Pinjam : ")

        daftar_data = baca_data()
        data_baru = [len(daftar_data) + 1, kode_buku, judul_buku, peminjam,
                     lama_pinjam, hitung_biaya(lama_pinjam),
                     cek_status(lama_pinjam)]
        daftar_data.append(data_baru)

        if simpan_data(daftar_data):
            print("Data berhasil disimpan.")


# Fitur Read: menampilkan data dan ringkasan
def tampilkan_data():
    daftar_data = baca_data()
    if len(daftar_data) == 0:
        print("\nBelum ada data peminjaman. Silakan tambah data dulu ya.")
        return

    print("\n--- DATA PEMINJAMAN ---")
    cetak_tabel(daftar_data)

    total_biaya, rata_rata, jumlah_terlambat = hitung_ringkasan(daftar_data)
    print(f"Total Biaya Peminjaman      : Rp{total_biaya:,}")
    print(f"Rata-rata Lama Pinjam       : {rata_rata:.2f} hari")
    print(f"Jumlah Peminjaman Terlambat : {jumlah_terlambat}")


# Menampilkan daftar No dan Kode Buku, lalu mengembalikan posisi pilihan
def pilih_data(daftar_data):
    print("\nNo  | Kode Buku")
    print("----+-----------")
    for baris in daftar_data:
        print(f"{baris[0]:<3} | {baris[1]}")

    try:
        nomor = int(input("Pilih No: "))
    except ValueError:
        print("Nomor harus berupa angka!")
        return None

    if nomor < 1 or nomor > len(daftar_data):
        print("Nomor tidak ditemukan!")
        return None

    return nomor - 1


# Fitur Update: mengubah data peminjaman
def ubah_data():
    daftar_data = baca_data()
    if len(daftar_data) == 0:
        print("\nBelum ada data yang bisa diubah.")
        return

    posisi = pilih_data(daftar_data)
    if posisi is None:
        return

    baris = daftar_data[posisi]
    print("Tekan ENTER jika tidak ingin mengubah.")

    kode_baru = input(f"Kode Buku [{baris[1]}]: ").strip()
    judul_baru = input(f"Judul Buku [{baris[2]}]: ").strip()
    peminjam_baru = input(f"Peminjam [{baris[3]}]: ").strip()
    lama_baru = input_lama_pinjam(f"Lama Pinjam [{baris[4]}]: ", True)

    if kode_baru != "":
        baris[1] = kode_baru
    if judul_baru != "":
        baris[2] = judul_baru
    if peminjam_baru != "":
        baris[3] = peminjam_baru
    if lama_baru is not None:
        baris[4] = lama_baru

    baris[5] = hitung_biaya(baris[4])
    baris[6] = cek_status(baris[4])

    if konfirmasi("Simpan perubahan?"):
        if simpan_data(daftar_data):
            print("Data berhasil diubah.")
    else:
        print("Perubahan dibatalkan.")


# Fitur Delete: menghapus data lalu mengurutkan ulang No
def hapus_data():
    daftar_data = baca_data()
    if len(daftar_data) == 0:
        print("\nBelum ada data yang bisa dihapus.")
        return

    posisi = pilih_data(daftar_data)
    if posisi is None:
        return

    if not konfirmasi(f"Yakin hapus data {daftar_data[posisi][1]}?"):
        print("Penghapusan dibatalkan.")
        return

    daftar_data.pop(posisi)

    # Renumber kolom No
    for urutan in range(len(daftar_data)):
        daftar_data[urutan][0] = urutan + 1

    if simpan_data(daftar_data):
        print("Data berhasil dihapus.")
