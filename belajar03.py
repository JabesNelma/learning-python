# ============================================
# Belajar Python #03: Aturan Dasar Penulisan Sintaks Python
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-sintaks/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #03")
print("Aturan Dasar Penulisan Sintaks Python")
print("=" * 50)

# 1. Case Sensitive
nama = "budi"
Nama = "Budi"
print("Case sensitive: nama =", nama, ", Nama =", Nama)

# 2. Komentar
# Ini adalah komentar satu baris
"""
Ini adalah komentar
multibaris
"""
print("Komentar tidak akan dieksekusi.")

# 3. Indentasi (spasi/tab) sangat penting!
if 5 > 2:
    print("Indentasi: 5 lebih besar dari 2")  # harus ada indentasi

# 4. Statement bisa ditulis dalam satu baris atau lebih
umur = 20; print("Umur:", umur)  # titik koma opsional

# 5. String bisa pakai '...' atau "..."
print('Ini string dengan kutip tunggal')
print("Ini string dengan kutip ganda")

print("\nAturan dasar selesai.")