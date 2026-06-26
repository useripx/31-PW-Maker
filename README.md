<div align="center">

# 🔑 Password Maker (CLI & GUI)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-blue?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Repo Size](https://img.shields.io/github/repo-size/useripx/31-PW-Maker?style=for-the-badge&color=blue)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-Free-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Selesai-brightgreen?style=for-the-badge)
![PyInstaller](https://img.shields.io/badge/Build-PyInstaller-orange?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-1-blueviolet?style=for-the-badge)

**Pembuat kata sandi acak yang aman dengan opsi ekspor ke berkas teks, tersedia dalam versi Command Line dan Antarmuka Grafis (Tkinter).**

*Dibuat oleh Yogi Ario Pratama — NPM: 2313020004 — Proyek Semester 1*

---

</div>

## 📖 Deskripsi

**Proyek 31 (PW Maker)** adalah program pembuat kata sandi acak (*Random Password Generator*) yang menggunakan modul bawaan Python `string` dan `random` untuk menghasilkan deretan karakter yang kuat, terdiri dari kombinasi huruf besar-kecil, angka, dan simbol tanda baca (*punctuation*).

Seperti proyek sebelumnya, proyek ini menyediakan dua varian skrip:
1. **Versi CLI (`pwm.py`)** — Berbasis teks, dibatasi maksimal panjang kata sandi 50 karakter.
2. **Versi GUI (`pwg.py`)** — Berbasis *Graphical User Interface* menggunakan Tkinter, dibatasi maksimal 55 karakter, dilengkapi dialog penyimpan berkas standar (*Save As*).

## ✨ Fitur Utama

- 🎲 **Generator Acak Kuat** — Memanfaatkan kompilasi ASCII *Letters*, *Digits*, dan *Punctuation* untuk menciptakan kata sandi dengan kompleksitas tinggi.
- 💾 **Fitur Simpan ke File** — Anda dapat menyimpan *password* hasil *generate* langsung ke file `.txt` untuk dokumentasi.
- 📐 **Batas Panjang Karakter** — Dilengkapi penanganan *error handling* (`try/except`) untuk mencegah pengguna memasukkan angka berlebih (Maksimal 50 untuk CLI, 55 untuk GUI).
- 🖼️ **Dual Interface** — Pilih mode yang paling sesuai dengan preferensi Anda (Terminal/CLI atau Jendela GUI).

## 📁 Struktur Proyek

```
31 PW Maker/
├── pwg.py          # Versi GUI (Tkinter) 
├── pwg.spec        # Konfigurasi build PyInstaller untuk versi GUI
├── pwm.py          # Versi CLI (Terminal)
├── img.ico         # Icon aplikasi
├── build/          # Direktori build sementara (PyInstaller)
└── dist/           # Direktori hasil kompilasi executable (.exe)
```

## 🚀 Cara Menjalankan

### Prasyarat

Proyek ini 100% menggunakan modul standar bawaan Python (Standard Library). Anda hanya memerlukan **Python 3.x** terinstal pada perangkat Anda. Tidak ada pustaka eksternal yang perlu dipasang.

### Menjalankan Versi GUI (Tkinter)

Arahkan terminal ke dalam direktori ini, lalu jalankan:
```bash
python pwg.py
```
Akan muncul jendela berjudul "Password Maker". Masukkan panjang kata sandi, lalu tekan tombol **Buat Password**. Kotak *messagebox* akan mengkonfirmasi apakah Anda ingin menyimpannya ke berkas `.txt` atau tidak.

### Menjalankan Versi CLI (Terminal)

Arahkan terminal ke dalam direktori ini, lalu jalankan:
```bash
python pwm.py
```

### Contoh Output (CLI)

```text
Masukkan panjang password yang diinginkan (maks 50 karakter): 16
Password Anda:  G7#k!ZpL@9q$X2w^
Apakah Anda ingin menyimpan password ini ke file? (ya/tidak): ya
Password telah disimpan dalam file 'password.txt'.
```

## 🛠️ Teknologi

| Komponen | Detail |
|----------|--------|
| Bahasa | Python 3.x |
| GUI Framework | `tkinter` & `tkinter.messagebox` (Built-in) |
| Logika Acak | Modul `random` & `string` (Built-in) |
| File I/O | Modul bawaan `open()` untuk `.txt` file |
| Eksekusi | OS Independent (Windows/Mac/Linux) |

---

## 👤 Author & Kontak

**Yogi Ario Pratama**

Jika Anda memiliki pertanyaan seputar kode ini atau ingin berdiskusi, silakan hubungi saya melalui WhatsApp:
📱 **[Chat via WhatsApp (wa.me/6281358113087)](https://wa.me/6281358113087)**

---

### 💖 Donasi

Dukungan Anda sangat berarti agar saya dapat terus semangat belajar dan mengembangkan proyek-proyek open-source lainnya. Jika berkenan memberikan donasi/apresiasi, Anda dapat menyalurkannya melalui:

💳 **Bank Seabank**

- No Rekening: **901497113744**
- Atas Nama: **Yogi Ario Pratama**

---

<div align="center">

*Proyek Mata Kuliah — Semester 1 — Teknik Informatika UNP*

</div>
