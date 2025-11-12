import datetime
import os

# Template buku
buku_template = {
    'judul': 'Judul Buku',
    'penulis': 'Nama Penulis',
    'tahun': 0000,
    'tgl_pinjam_terakhir': datetime.date.today(),
    'status': 'Tersedia'
}

# Data utama (multi key dictionary)
data_buku = {}

while True:
    os.system("cls" if os.name == "nt" else "clear")
    print("=== Sistem Manajemen Perpustakaan HSR ===")
    print("1. Tambah Buku Baru")
    print("2. Lihat Semua Buku")
    print("3. Keluar")

    menu = input("\nPilih menu (1/2/3): ")

    if menu == '1':
        # Input data buku
        key = input("Masukkan Kode Buku (unik): ")

        judul = input("Judul Buku: ")
        penulis = input("Penulis: ")
        tahun = int(input("Tahun Terbit: "))
        tgl_pinjam = input("Tanggal terakhir dipinjam (YYYY-MM-DD): ")
        status = input("Status (Tersedia/Tidak): ")

        # Copy template & masukkan data
        buku_baru = buku_template.copy()
        buku_baru['judul'] = judul
        buku_baru['penulis'] = penulis
        buku_baru['tahun'] = tahun
        buku_baru['tgl_pinjam_terakhir'] = datetime.datetime.strptime(tgl_pinjam, "%Y-%m-%d").date()
        buku_baru['status'] = status.capitalize()

        # Masukkan ke dictionary utama
        data_buku[key] = buku_baru

        print("\n Buku berhasil ditambahkan!")
        input("Tekan Enter untuk lanjut...")

    elif menu == '2':
        if len(data_buku) == 0:
            print("\nBelum ada data buku")
        else:
            print("\nDaftar Buku yang Tersimpan:\n")
            print(f"{'KEY':<10} {'JUDUL':<25} {'PENULIS':<20} {'TAHUN':<6} {'TERAKHIR PINJAM':<15} {'STATUS'}")
            print("-"*85)
            for key, buku in data_buku.items():
                print(f"{key:<10} {buku['judul']:<25} {buku['penulis']:<20} {buku['tahun']:<6} {buku['tgl_pinjam_terakhir']:<15} {buku['status']}")
        input("\nTekan Enter untuk lanjut...")

    elif menu == '3':
        print("Bye bye~ Semoga buku-bukunya gak ilang")
        break
    else:
        print("Pilihan gak valid!")
        input("Tekan Enter buat coba lagi...")
