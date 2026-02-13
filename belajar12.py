# ============================================
# Belajar Python #12: Fungsi di Python
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-fungsi/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #12")
print("Fungsi di Python")
print("=" * 50)

# 1. Fungsi tanpa parameter
def sapa():
    """Fungsi untuk menyapa."""
    print("Halo! Selamat belajar Python.")

sapa()  # panggil fungsi

# 2. Fungsi dengan parameter
def salam(nama):
    print(f"Halo, {nama}!")

salam("Andi")
salam("Budi")

# 3. Fungsi dengan return value
def tambah(a, b):
    hasil = a + b
    return hasil

hasil_tambah = tambah(5, 3)
print("5 + 3 =", hasil_tambah)

# 4. Fungsi dengan parameter default
def pangkat(bilangan, eksponen=2):
    return bilangan ** eksponen

print("2^3 =", pangkat(2, 3))
print("5^2 =", pangkat(5))  # menggunakan default eksponen=2

# 5. Fungsi dengan return banyak nilai
def operasi_dasar(a, b):
    jumlah = a + b
    kurang = a - b
    kali = a * b
    bagi = a / b
    return jumlah, kurang, kali, bagi

j, kr, kl, bg = operasi_dasar(10, 2)
print("10 dan 2: jumlah=", j, "kurang=", kr, "kali=", kl, "bagi=", bg)

# 6. Fungsi dengan dokumentasi
def luas_lingkaran(r):
    """Menghitung luas lingkaran.
    
    Args:
        r (float): jari-jari
    Returns:
        float: luas lingkaran
    """
    import math
    return math.pi * r * r

print("Luas lingkaran r=7:", luas_lingkaran(7))
print("Dokumentasi fungsi:")
print(luas_lingkaran.__doc__)