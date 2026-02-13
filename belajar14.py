# ============================================
# Belajar Python #14: *args dan **kwargs pada Python
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-args-kwargs/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #14")
print("*args dan **kwargs")
print("=" * 50)

# 1. *args - menerima argumen posisi sebanyak-banyaknya
def jumlahkan(*args):
    """Menjumlahkan semua angka yang diberikan."""
    print("Argumen yang diterima (tuple):", args)
    total = 0
    for angka in args:
        total += angka
    return total

print("Jumlah 1,2,3 =", jumlahkan(1, 2, 3))
print("Jumlah 10,20,30,40 =", jumlahkan(10, 20, 30, 40))

# 2. **kwargs - menerima keyword arguments sebanyak-banyaknya
def biodata(**kwargs):
    """Menampilkan biodata dari keyword arguments."""
    print("Keyword arguments (dictionary):", kwargs)
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print("\nBiodata:")
biodata(nama="Dewi", umur=25, kota="Bandung")
biodata(nama="Budi", pekerjaan="Programmer", hobi="Membaca")

# 3. Kombinasi biasa, *args, **kwargs
def fungsi_lengkap(nama, *args, **kwargs):
    print(f"Nama: {nama}")
    print("args:", args)
    print("kwargs:", kwargs)

print("\nKombinasi:")
fungsi_lengkap("Andi", 1, 2, 3, umur=30, alamat="Jakarta")

# 4. Membongkar list/tuple/dict ke argumen fungsi
def cetak_nama(nama1, nama2, nama3):
    print("Nama1:", nama1)
    print("Nama2:", nama2)
    print("Nama3:", nama3)

daftar_nama = ["Ali", "Budi", "Citra"]
print("\nMembongkar list ke *args:")
cetak_nama(*daftar_nama)  # sama seperti cetak_nama("Ali","Budi","Citra")

data_dict = {"nama1": "Doni", "nama2": "Eka", "nama3": "Fajar"}
print("\nMembongkar dict ke **kwargs:")
cetak_nama(**data_dict)

print("\nSelesai.")