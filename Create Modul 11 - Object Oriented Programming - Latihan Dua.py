
# Reyhan Putra Adiyatama
# 065002600008
# Object Oriented Programming pada Python

class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    # Method Getter
    def get_nama(self):
        return self.nama

    def get_nilai(self):
        return self.nilai

    # Method Setter
    def set_nama(self, nama):
        self.nama = nama

    def set_nilai(self, nilai):
        self.nilai = nilai


mahasiswa = None

while True:
    print("\n===== PROGRAM OOP =====")
    print("1. Mendeklarasikan Objek")
    print("2. Menampilkan Objek")
    print("3. Merubah Nilai Objek")
    print("4. Menghapus Objek")
    print("5. Keluar Dari Program")

    pilihan = input("\nMasukkan Pilihan (1/2/3/4/5): ")

    if pilihan == "1":
        nama = input("Masukkan Nama: ")
        nilai = input("Masukkan Nilai: ")

        mahasiswa = Mahasiswa(nama, nilai)
        print("Data Berhasil Ditambahkan")

    elif pilihan == "2":
        if mahasiswa is not None:
            print("\nNama:", mahasiswa.get_nama())
            print("Nilai:", mahasiswa.get_nilai())
        else:
            print("Data Mahasiswa Belum Ada")

    elif pilihan == "3":
        if mahasiswa is not None:
            ubah = input("Apa yang ingin diubah (Nama/Nilai): ")

            if ubah.lower() == "nama":
                nama_baru = input("Masukkan Nama Baru: ")
                mahasiswa.set_nama(nama_baru)
                print("Data Nama Berhasil Diubah")

            elif ubah.lower() == "nilai":
                nilai_baru = input("Masukkan Nilai Baru: ")
                mahasiswa.set_nilai(nilai_baru)
                print("Data Nilai Berhasil Diubah")

            else:
                print("Pilihan Tidak Tersedia")
        else:
            print("Data Mahasiswa Belum Ada")

    elif pilihan == "4":
        if mahasiswa is not None:
            mahasiswa = None
            print("Data Berhasil Dihapus")
        else:
            print("Data Mahasiswa Belum Ada")

    elif pilihan == "5":
        print("Terima Kasih Sudah Menggunakan Program Saya")
        break

    else:
        print("Pilihan Tidak Valid, Silakan Coba Lagi")
