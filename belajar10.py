# ============================================
# Belajar Python #10: Struktur Data Tuple
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-tuple/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #10")
print("Struktur Data Tuple")
print("=" * 50)

# Tuple adalah list yang tidak bisa diubah (immutable)
warna = ("merah", "hijau", "biru")
print("Tuple warna:", warna)

# 1. Akses elemen (sama seperti list)
print("\n1. Akses elemen:")
print("Elemen pertama:", warna[0])
print("Elemen terakhir:", warna[-1])
print("Dua elemen pertama:", warna[:2])

# 2. Tuple tidak bisa diubah
print("\n2. Tuple bersifat immutable:")
# warna[1] = "kuning"  # Baris ini akan error jika dijalankan
print("Tuple tidak mendukung assignment item.")

# 3. Tuple bisa berisi berbagai tipe
data = ("Python", 3.9, True)
print("\nTuple campuran:", data)

# 4. Tuple dengan satu elemen (perlu koma)
tuple_satu = ("apel",)   # tanpa koma akan dianggap string
print("Tuple satu elemen:", tuple_satu)
print("Tipe:", type(tuple_satu))

# 5. Operasi tuple
print("\n5. Operasi tuple:")
print("Panjang tuple:", len(warna))
print("Gabung tuple:", warna + ("kuning", "ungu"))
print("Ulang tuple:", ("ha",) * 3)

# 6. Iterasi tuple
print("\n6. Iterasi tuple:")
for w in warna:
    print("-", w)

# 7. Konversi list ke tuple dan sebaliknya
list_buah = ["apel", "mangga"]
tuple_buah = tuple(list_buah)
print("\nKonversi list ke tuple:", tuple_buah)
list_baru = list(tuple_buah)
print("Konversi tuple ke list:", list_baru)