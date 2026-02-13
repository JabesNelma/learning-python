# ============================================
# Belajar Python #07: Percabangan di Python
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-percabangan/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #07")
print("Percabangan (if/elif/else)")
print("=" * 50)

# Contoh 1: if sederhana
nilai = 80
print(f"Nilai: {nilai}")
if nilai >= 75:
    print("Selamat, Anda lulus!")

# Contoh 2: if-else
umur = 17
print(f"\nUmur: {umur}")
if umur >= 18:
    print("Anda sudah dewasa.")
else:
    print("Anda masih anak-anak.")

# Contoh 3: if-elif-else
skor = 85
print(f"\nSkor: {skor}")
if skor >= 90:
    grade = "A"
elif skor >= 80:
    grade = "B"
elif skor >= 70:
    grade = "C"
elif skor >= 60:
    grade = "D"
else:
    grade = "E"
print(f"Nilai huruf: {grade}")

# Contoh 4: Percabangan bersarang
print("\nPercabangan bersarang:")
jenis_kelamin = "Pria"
umur = 25
if jenis_kelamin == "Pria":
    if umur >= 17:
        print("Wajib militer.")
    else:
        print("Belum wajib militer.")
else:
    print("Tidak wajib militer.")

# Contoh 5: Operasi ternary
print("\nOperasi ternary:")
lulus = "Lulus" if nilai >= 75 else "Tidak Lulus"
print(lulus)

print("\nSelesai.")