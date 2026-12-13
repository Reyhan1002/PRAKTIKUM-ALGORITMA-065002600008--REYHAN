
#Reyhan Putra Adiyatama
#065002600008
#Search, List, & Sorting

def selection_sort(data):
    for i in range(len(data)):
        terkecil = i

        for j in range(i + 1, len(data)):
            if data[j] < data[terkecil]:
                terkecil = j

        temp = data[i]
        data[i] = data[terkecil]
        data[terkecil] = temp


def binary_search(data, cari):
    kiri = 0
    kanan = len(data) - 1

    while kiri <= kanan:
        tengah = (kiri + kanan) // 2

        if data[tengah] == cari:
            return tengah
        elif data[tengah] < cari:
            kiri = tengah + 1
        else:
            kanan = tengah - 1

    return -1


# Program utama
data = list(map(int, input("Masukkan angka: ").split()))

print("Data awal:", data)

selection_sort(data)

print("Data setelah sorting:", data)

cari = int(input("Masukkan angka yang dicari: "))

hasil = binary_search(data, cari)

if hasil == -1:
    print("Angka tidak ditemukan")
else:
    print("Angka ditemukan pada indeks:", hasil)
