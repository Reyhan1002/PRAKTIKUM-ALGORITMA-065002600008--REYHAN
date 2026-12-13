
# Reyhan Putra Adiyatama
# 065002600008
# Object Oriented Programming pada Python

class Mahasiswa:
    total_mahasiswa = 0

    def __init__(self, nama, nim, angkatan):
        self.nama = nama
        self.nim = nim
        self.angkatan = angkatan

        Mahasiswa.total_mahasiswa += 1

    def tampilkan_biodata(self):
        print("\nNama:", self.nama)
        print("NIM:", self.nim)
        print("Angkatan:", self.angkatan)


# Perulangan input mahasiswa
while True:
    nama = input("Masukkan Namamu: ")
    nim = input("Masukkan NIM kamu: ")
    angkatan = input("Masukkan Tahun Angkatanmu: ")

    # Membuat objek mahasiswa
    mhs = Mahasiswa(nama, nim, angkatan)

    # Menampilkan biodata
    mhs.tampilkan_biodata()

    # Menampilkan total mahasiswa
    print("\nTotal Mahasiswa", Mahasiswa.total_mahasiswa)

    # Menanyakan apakah ingin input lagi
    ulang = input("\nInput mahasiswa lagi? (y/n): ")

    if ulang.lower() != "y":
        print("\nProgram selesai.")
        break
