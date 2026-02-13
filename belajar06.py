# ============================================
# Belajar Python #06: Operator di Python
# Author  : Jabes
# Year    : 2021
# Source  : https://www.petanikode.com/python-operator/
# ============================================

print("=" * 50)
print("BELAJAR PYTHON #06")
print("Operator di Python")
print("=" * 50)

a = 10
b = 3

# 1. Operator Aritmatika
print("1. OPERATOR ARITMATIKA")
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} // {b} = {a // b}")  # pembagian bulat
print(f"{a} % {b} = {a % b}")    # sisa bagi
print(f"{a} ** {b} = {a ** b}")  # pangkat

# 2. Operator Perbandingan
print("\n2. OPERATOR PERBANDINGAN")
print(f"{a} > {b}  = {a > b}")
print(f"{a} < {b}  = {a < b}")
print(f"{a} >= {b} = {a >= b}")
print(f"{a} <= {b} = {a <= b}")
print(f"{a} == {b} = {a == b}")
print(f"{a} != {b} = {a != b}")

# 3. Operator Logika
print("\n3. OPERATOR LOGIKA")
x = True
y = False
print(f"x = {x}, y = {y}")
print(f"x and y = {x and y}")
print(f"x or y  = {x or y}")
print(f"not x   = {not x}")

# 4. Operator Penugasan
print("\n4. OPERATOR PENUGASAN")
c = 5
print(f"c = {c}")
c += 2  # c = c + 2
print(f"c += 2 -> {c}")
c -= 1  # c = c - 1
print(f"c -= 1 -> {c}")
c *= 3
print(f"c *= 3 -> {c}")
c /= 2
print(f"c /= 2 -> {c}")

# 5. Operator Keanggotaan
print("\n5. OPERATOR KEANGGOTAAN")
listku = [1, 2, 3, 4]
print(f"2 in {listku} -> {2 in listku}")
print(f"5 not in {listku} -> {5 not in listku}")

# 6. Operator Identitas
print("\n6. OPERATOR IDENTITAS")
p = [1, 2]
q = [1, 2]
r = p
print(f"p is r -> {p is r}")
print(f"p is q -> {p is q}")
print(f"p == q -> {p == q}")