# � Belajar Python dari Nol

> Proyek belajar Python pribadi milik **Jabes** — Dibuat sejak **2021**

---

## 📖 Tentang Proyek Ini

Ini adalah proyek belajar **Python** yang dibuat pada tahun **2021**. Proyek ini berisi kumpulan latihan dan catatan belajar bahasa pemrograman Python dari dasar hingga konsep menengah.

Sumber belajar utama berasal dari website **[Petani Kode - Tutorial Python](https://www.petanikode.com/tutorial/python/)**. Makanya semua file di sini menggunakan bahasa Indonesia 😄

Python adalah bahasa pemrograman tingkat tinggi yang banyak digunakan untuk:
- 🌐 Pengembangan Web (Backend) — Django, Flask
- 🤖 Machine Learning & AI — TensorFlow, PyTorch
- 📊 Data Science & Analisis Data — Pandas, NumPy
- 🖥️ Aplikasi Desktop — Tkinter, PyQt
- 📡 Internet of Things (IoT)
- 🔧 Scripting & Otomasi

---

## 🚀 Cara Clone Repository

```bash
# Clone repository ini ke komputer kamu
git clone https://github.com/jabes/aprende-py.git

# Masuk ke folder proyek
cd aprende-py
```

Atau jika ingin clone dengan SSH:
```bash
git clone git@github.com:jabes/aprende-py.git
cd aprende-py
```

---

## ⚙️ Cara Setup / Persiapan

### 1. Install Python

Pastikan Python sudah terinstall di komputer kamu:

**Windows:**
1. Download Python dari [python.org](https://www.python.org/downloads/)
2. Jalankan installer, **centang "Add Python to PATH"**
3. Klik **Install Now**
4. Buka Command Prompt, ketik:
   ```bash
   python --version
   ```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3
python3 --version
```

**macOS:**
```bash
brew install python3
python3 --version
```

### 2. Pilih Text Editor / IDE

Disarankan menggunakan salah satu:
- **Visual Studio Code** (Recommended ✅) — [Download](https://code.visualstudio.com/)
- **PyCharm** — [Download](https://www.jetbrains.com/pycharm/)
- **IDLE** (Bawaan Python)
- **Sublime Text**

### 3. Jalankan File Python

```bash
# Jalankan file satu per satu
python belajar01.py
python belajar02.py
# ... dan seterusnya

# Atau jalankan semua sekaligus
for i in $(seq -w 1 14); do echo "===== belajar$i.py =====" && python belajar$i.py && echo ""; done
```

---

## 📁 Struktur File & Penjelasan Lengkap

### 🇮🇩 Seri Belajar Python (Sumber: Petani Kode)

| No | File | Topik | Penjelasan |
|----|------|-------|------------|
| 01 | [belajar01.py](belajar01.py) | Mengenal Bahasa Pemrograman Python | Pengenalan Python, sejarah, kegunaan, dan program `Hello World` pertama |
| 02 | [belajar02.py](belajar02.py) | Persiapan Pemrograman Python di Windows | Cara install Python, setup PATH, dan memilih text editor |
| 03 | [belajar03.py](belajar03.py) | Aturan Dasar Penulisan Sintaks Python | Case sensitive, komentar, indentasi, penulisan string |
| 04 | [belajar04.py](belajar04.py) | Variabel dan Tipe Data | Variabel, string, integer, float, boolean, NoneType, `type()` |
| 05 | [belajar05.py](belajar05.py) | Fungsi Input dan Output | `print()`, `input()`, konversi tipe data, format string (`f-string`) |
| 06 | [belajar06.py](belajar06.py) | Operator di Python | Operator aritmatika, perbandingan, logika, penugasan, keanggotaan, identitas |
| 07 | [belajar07.py](belajar07.py) | Percabangan di Python | `if`, `elif`, `else`, percabangan bersarang, operasi ternary |
| 08 | [belajar08.py](belajar08.py) | Perulangan di Python | `for`, `while`, `range()`, `break`, `continue`, `else` pada loop |
| 09 | [belajar09.py](belajar09.py) | Struktur Data List | List, akses elemen, slicing, `append()`, `insert()`, `remove()`, `pop()`, `sort()` |
| 10 | [belajar10.py](belajar10.py) | Struktur Data Tuple | Tuple (immutable), akses elemen, konversi list ↔ tuple |
| 11 | [belajar11.py](belajar11.py) | Struktur Data Dictionary | Dictionary, key-value, `get()`, `keys()`, `values()`, `items()`, iterasi |
| 12 | [belajar12.py](belajar12.py) | Fungsi di Python | `def`, parameter, return value, parameter default, docstring |
| 13 | [belajar13.py](belajar13.py) | Fungsi Lambda | Lambda, `map()`, `filter()`, `sorted()`, lambda dalam fungsi |
| 14 | [belajar14.py](belajar14.py) | *args dan **kwargs | `*args`, `**kwargs`, unpacking list/tuple/dict ke argumen fungsi |

---

## 🎯 Tujuan Proyek

Proyek ini adalah **arsip belajar** dari nol tentang Python. File-file di sini merupakan hasil latihan saat pertama kali belajar bahasa pemrograman Python.

Tujuan utama:
- 📝 Mendokumentasikan perjalanan belajar Python
- 🔄 Sebagai referensi cepat untuk konsep-konsep dasar Python
- 🎓 Portofolio belajar dari awal

---

## 🛠️ Teknologi yang Digunakan

- **Python 3** — Bahasa pemrograman utama
- **Visual Studio Code** — Text editor / IDE
- **Git & GitHub** — Version control dan hosting repository
- **Bahasa Indonesia** — Karena belajar dari Petani Kode 😊

---

## 📚 Sumber Belajar

Proyek ini dibuat berdasarkan tutorial dari:

| Sumber | Link |
|--------|------|
| 📖 Petani Kode - Tutorial Python | [petanikode.com/tutorial/python](https://www.petanikode.com/tutorial/python/) |
| 📘 Belajar #01: Mengenal Python | [petanikode.com/python-linux](https://www.petanikode.com/python-linux/) |
| 📘 Belajar #02: Persiapan di Windows | [petanikode.com/python-windows](https://www.petanikode.com/python-windows/) |
| 📘 Belajar #03: Sintaks Python | [petanikode.com/python-sintaks](https://www.petanikode.com/python-sintaks/) |
| 📘 Belajar #04: Variabel & Tipe Data | [petanikode.com/python-variabel-dan-tipe-data](https://www.petanikode.com/python-variabel-dan-tipe-data/) |
| 📘 Belajar #05: Input & Output | [petanikode.com/python-input-output](https://www.petanikode.com/python-input-output/) |
| 📘 Belajar #06: Operator | [petanikode.com/python-operator](https://www.petanikode.com/python-operator/) |
| 📘 Belajar #07: Percabangan | [petanikode.com/python-percabangan](https://www.petanikode.com/python-percabangan/) |
| 📘 Belajar #08: Perulangan | [petanikode.com/python-perulangan](https://www.petanikode.com/python-perulangan/) |
| 📘 Belajar #09: List | [petanikode.com/python-list](https://www.petanikode.com/python-list/) |
| 📘 Belajar #10: Tuple | [petanikode.com/python-tuple](https://www.petanikode.com/python-tuple/) |
| 📘 Belajar #11: Dictionary | [petanikode.com/python-dictionary](https://www.petanikode.com/python-dictionary/) |
| 📘 Belajar #12: Fungsi | [petanikode.com/python-fungsi](https://www.petanikode.com/python-fungsi/) |
| 📘 Belajar #13: Lambda | [petanikode.com/python-lambda](https://www.petanikode.com/python-lambda/) |
| 📘 Belajar #14: *args & **kwargs | [petanikode.com/python-args-kwargs](https://www.petanikode.com/python-args-kwargs/) |

---

## 👨‍💻 Tentang Pembuat

**Jabes** — Seorang developer yang sedang belajar dan mengembangkan skill di bidang pemrograman.

- 🐍 Belajar Python sejak 2021
- 📁 Proyek ini adalah dokumentasi perjalanan belajar

---

## 📝 Catatan

Proyek ini **BUKAN** proyek profesional atau proyek klien. Ini murni **proyek belajar pribadi** untuk mendokumentasikan perjalanan belajar dari awal.

Jadi kalau ada kode yang masih sederhana atau belum rapi, itu wajar karena ini memang hasil belajar dari nol! 😅

---

## 🙏 Terima Kasih

Terima kasih khusus kepada:
- **[Petani Kode](https://www.petanikode.com/)** — Untuk tutorial Python yang sangat membantu
- **Python.org** — Untuk dokumentasi resmi Python
- **GitHub** — Untuk platform yang memungkinkan menyimpan dan membagikan proyek ini

---

**Made with ❤️ by Jabes — 2021**
