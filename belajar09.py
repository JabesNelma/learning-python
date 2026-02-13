# ============================================
# Belajar Python #09: Struktur Data List
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-list/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #09")
print("Struktur Data List")
print("=" * 50)

# Membuat list
buah = ["apel", "mangga", "jeruk"]
print("List buah:", buah)

# 1. Akses elemen
print("\n1. Akses elemen:")
print("Elemen pertama:", buah[0])
print("Elemen terakhir:", buah[-1])
print("Dua elemen pertama:", buah[:2])

# 2. Mengubah elemen
print("\n2. Mengubah elemen:")
buah[1] = "pisang"
print("Setelah diubah:", buah)

# 3. Menambah elemen
print("\n3. Menambah elemen:")
buah.append("durian")      # tambah di akhir
print("Setelah append:", buah)
buah.insert(1, "anggur")   # tambah di indeks 1
print("Setelah insert:", buah)

# 4. Menghapus elemen
print("\n4. Menghapus elemen:")
buah.remove("apel")        # hapus berdasarkan nilai
print("Setelah remove('apel'):", buah)
buah.pop()                # hapus elemen terakhir
print("Setelah pop():", buah)
del buah[0]              # hapus berdasarkan indeks
print("Setelah del buah[0]:", buah)

# 5. Operasi lain
print("\n5. Operasi lain:")
angka = [4, 2, 5, 1, 3]
print("List angka:", angka)
print("Panjang list:", len(angka))
print("Nilai maks:", max(angka))
print("Nilai min:", min(angka))
print("Jumlah:", sum(angka))

angka.sort()
print("Setelah sort:", angka)
angka.reverse()
print("Setelah reverse:", angka)

# 6. Iterasi list
print("\n6. Iterasi:")
for i, b in enumerate(buah):
    print(f"Indeks {i}: {b}")