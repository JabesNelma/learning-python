# ============================================
# Belajar Python #13: Fungsi Lambda di Python
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-lambda/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #13")
print("Fungsi Lambda")
print("=" * 50)

# Lambda adalah fungsi anonim satu baris

# 1. Lambda sederhana
kuadrat = lambda x: x ** 2
print("Lambda: kuadrat dari 5 =", kuadrat(5))

# 2. Lambda dengan dua parameter
jumlah = lambda a, b: a + b
print("Lambda: 7 + 8 =", jumlah(7, 8))

# 3. Lambda tanpa nama (langsung panggil)
print("Lambda langsung:", (lambda x, y: x * y)(4, 5))

# 4. Lambda dengan map()
angka = [1, 2, 3, 4, 5]
kuadrat_list = list(map(lambda x: x ** 2, angka))
print("Map + lambda:", kuadrat_list)

# 5. Lambda dengan filter()
genap = list(filter(lambda x: x % 2 == 0, angka))
print("Filter + lambda (genap):", genap)

ganjil = list(filter(lambda x: x % 2 != 0, angka))
print("Filter + lambda (ganjil):", ganjil)

# 6. Lambda dengan sorted()
data = [("apel", 3), ("jeruk", 1), ("mangga", 2)]
data.sort(key=lambda item: item[1])
print("Sorted berdasarkan jumlah:", data)

# 7. Lambda dalam fungsi
def kali(n):
    return lambda x: x * n

kali_2 = kali(2)
kali_3 = kali(3)
print("kali_2(5) =", kali_2(5))
print("kali_3(5) =", kali_3(5))