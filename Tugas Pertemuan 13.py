katalog = {
    "apel" : 5000,
    "pisang" : 3000,
    "jeruk": 7000,
    "anggur" : 15000
}

keranjang = []

# 1. fungsi menambah barang ke keranjang
def tambah_barang(keranjang, nama, jumlah, harga):
    keranjang.append({
        "Nama": nama,
        "Jumlah": jumlah,
        "Harga": harga
    })


# 2. fungsi menghitung total
def hitung_total(keranjang):
    total = 0
    for item in keranjang:
        total += item["Jumlah"] * item["Harga"]
    return total


# 3. fungsi menampilkan total
def tampilkan_total(total):
    print(f"\nTotal harga belanja: {total}")


# --- PROGRAM UTAMA ---
while True:
    perintah = input("Masukkan buah yang ingin anda beli: ").lower()

    if perintah not in katalog:
        print("Maaf buah tidak tersedia")
        continue

    jumlah = int(input("Masukkan jumlah buah yang ingin anda beli: "))

    # panggil fungsi tambah
    tambah_barang(keranjang, perintah, jumlah, katalog[perintah])

    again = input("Ada lagi? (ya/tidak): ").lower()
    if again == "ya":
        continue
    if again == "tidak":
        break


# ketika belanja selesai, hitung & tampilkan
total = hitung_total(keranjang)
tampilkan_total(total)
