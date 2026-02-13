# ============================================
# Belajar Python #08: Perulangan di Python
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-perulangan/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #08")
print("Perulangan (Loop)")
print("=" * 50)

# 1. Perulangan FOR
print("1. FOR loop:")
for i in range(5):      # 0 sampai 4
    print("i =", i)

print("\nFor dengan range(1,6):")
for i in range(1, 6):   # 1 sampai 5
    print(i, end=" ")
print()

# For pada list
print("\nFor pada list:")
buah = ["apel", "mangga", "jeruk"]
for b in buah:
    print("-", b)

# 2. Perulangan WHILE
print("\n2. WHILE loop:")
j = 1
while j <= 5:
    print("j =", j)
    j += 1

# 3. BREAK (menghentikan loop)
print("\n3. Contoh BREAK:")
for i in range(1, 10):
    if i == 5:
        break
    print(i, end=" ")
print("\nLoop berhenti saat i = 5")

# 4. CONTINUE (melewati iterasi)
print("\n4. Contoh CONTINUE:")
for i in range(1, 10):
    if i % 2 == 0:
        continue
    print(i, end=" ")
print("\nHanya bilangan ganjil yang dicetak")

# 5. ELSE pada loop
print("\n5. ELSE pada loop:")
for i in range(3):
    print(i)
else:
    print("Loop selesai tanpa break.")