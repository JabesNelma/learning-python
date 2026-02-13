# ============================================
# Belajar Python #04: Mengenal Variabel dan Tipe Data
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-variabel-dan-tipe-data/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #04")
print("Variabel dan Tipe Data")
print("=" * 50)

# Variabel adalah tempat menyimpan nilai
nama = "Andi"        # string
umur = 25            # integer
tinggi = 175.5       # float
menikah = False      # boolean
hobi = None          # NoneType

print("Nama:", nama)
print("Umur:", umur)
print("Tinggi:", tinggi)
print("Menikah:", menikah)
print("Hobi:", hobi)

# Mengetahui tipe data
print("\nTipe data:")
print("Nama bertipe:", type(nama))
print("Umur bertipe:", type(umur))
print("Tinggi bertipe:", type(tinggi))
print("Menikah bertipe:", type(menikah))
print("Hobi bertipe:", type(hobi))

# Mengubah nilai variabel
umur = 26
print("\nUmur sekarang:", umur)

# Multiple assignment
x, y, z = 10, 20, 30
print("x, y, z =", x, y, z)