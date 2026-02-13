# ============================================
# Belajar Python #11: Struktur Data Dictionary
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-dictionary/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #11")
print("Struktur Data Dictionary")
print("=" * 50)

# Dictionary: pasangan key-value
siswa = {
    "nama": "Budi",
    "umur": 20,
    "kelas": "TI-1"
}
print("Dictionary siswa:", siswa)

# 1. Akses nilai
print("\n1. Akses nilai:")
print("Nama:", siswa["nama"])
print("Umur:", siswa.get("umur"))
# print(siswa["alamat"])  # akan error jika key tidak ada
print("Alamat (default):", siswa.get("alamat", "Tidak diketahui"))

# 2. Mengubah nilai
print("\n2. Mengubah nilai:")
siswa["umur"] = 21
print("Setelah umur diubah:", siswa)

# 3. Menambah pasangan baru
print("\n3. Menambah key baru:")
siswa["alamat"] = "Jakarta"
siswa["hobi"] = "membaca"
print("Setelah ditambah:", siswa)

# 4. Menghapus pasangan
print("\n4. Menghapus:")
del siswa["kelas"]
print("Setelah del kelas:", siswa)
alamat = siswa.pop("alamat")
print("Setelah pop alamat:", siswa)
print("Nilai alamat yang di-pop:", alamat)

# 5. Operasi dictionary
print("\n5. Operasi lain:")
print("Semua key:", siswa.keys())
print("Semua nilai:", siswa.values())
print("Semua item:", siswa.items())
print("Panjang dictionary:", len(siswa))

# 6. Iterasi dictionary
print("\n6. Iterasi:")
for key in siswa:
    print(f"{key}: {siswa[key]}")

print("\nDengan items():")
for key, value in siswa.items():
    print(f"{key} => {value}")

# 7. Dictionary dengan tipe campuran
mahasiswa = {
    "nim": "12345",
    "nilai": [80, 90, 85],
    "aktif": True
}
print("\nDictionary kompleks:", mahasiswa)
print("Nilai kedua:", mahasiswa["nilai"][1])