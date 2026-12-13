
#Reyhan Putra Adiyatama
#065002600008
#Search, List, & Sorting

def bubble_sort(data, n):
    if n <= 1:
        return

    for i in range(n - 1):
        if data[i] > data[i + 1]:
            temp = data[i]
            data[i] = data[i + 1]
            data[i + 1] = temp

    bubble_sort(data, n - 1)


# Program Utama
data = list(map(int, input("Masukkan angka: ").split()))

print("Data sebelum diurutkan:", data)

bubble_sort(data, len(data))

print("Data setelah diurutkan:", data)
