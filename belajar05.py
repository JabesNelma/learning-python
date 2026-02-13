# ============================================
# Belajar Python #05: Fungsi Input dan Output
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-input-output/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #05")
print("Fungsi Input dan Output")
print("=" * 50)

# Output: print()
print("Ini adalah output menggunakan print().")

# Input: input() - Minta input dari pengguna
# Untuk contoh ini, kita tidak benar-benar meminta input (agar tidak terhenti)
# Tapi Anda bisa coba dengan menghapus komentar di bawah
# nama = input("Masukkan nama Anda: ")
# print("Halo, " + nama + "!")

# Simulasi input (tanpa interaksi)
nama = "Budi"
print("Halo,", nama)

# Input angka
angka_str = "25"  # simulasi input("Masukkan angka: ")
angka = int(angka_str)
print("Angka yang dimasukkan:", angka)
print("Tipe setelah konversi:", type(angka))

# Format output
print(f"Nama saya {nama}, umur {angka} tahun.")
print("Nama saya {}, umur {} tahun.".format(nama, angka))

print("\nSelesai.")