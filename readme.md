# 🤖 Chatbot AI Kampus (UBBG Banda Aceh)

## 📌 Deskripsi Proyek

Proyek ini adalah aplikasi **Chatbot AI Kampus** berbasis Python yang dapat menjawab pertanyaan mahasiswa seputar kampus UBBG Banda Aceh.
Chatbot ini menggunakan kombinasi:

* **NLP (TF-IDF)** untuk memahami pertanyaan
* **API Flask** untuk mengambil data kampus secara real-time
* **GUI Tkinter** untuk tampilan seperti aplikasi chat

---

## 🎯 Fitur Utama

* 💬 Chatbot berbasis GUI (mirip WhatsApp)
* 🧠 Pencarian jawaban menggunakan NLP (TF-IDF)
* 🌐 API kampus menggunakan Flask
* 🔄 Integrasi API + JSON dataset
* 🎨 Tampilan bubble chat (kiri-kanan)
* 🟢 Pembeda jawaban:

  * API (Hijau)
  * JSON (Abu)

---

## 📁 Struktur File

```
project/
│
├── chatbot.py        # Program utama chatbot (GUI)
├── api_server.py     # API kampus (Flask)
├── dataset.json      # Dataset pertanyaan & jawaban
└── README.md         # Dokumentasi proyek
```

---

## ⚙️ Teknologi yang Digunakan

* Python 3
* Flask (API)
* Scikit-learn (TF-IDF NLP)
* Tkinter (GUI)
* Requests (HTTP client)

---

## 🚀 Cara Instalasi

### 1. Install Python

Pastikan Python sudah terinstall:

```
python --version
```

---

### 2. Install Library

```
pip install flask scikit-learn requests
```

---

## ▶️ Cara Menjalankan

### 1️⃣ Jalankan API

```
py api_server.py
```

---

### 2️⃣ Jalankan Chatbot

(Buka terminal baru)

```
py chatbot.py
```

---

## 🧪 Cara Penggunaan

### 🔹 Pertanyaan API (Data Real-time)

* info kampus
* jadwal terbaru
* fasilitas kampus

---

### 🔹 Pertanyaan JSON (Dataset)

* lab komputer dimana
* perpustakaan buka jam berapa
* prodi ilmu komunikasi

---

## 🌐 Akses API via Browser

Contoh:

```
http://127.0.0.1:5000/api/kampus
http://127.0.0.1:5000/api/jadwal
http://127.0.0.1:5000/api/prodi
http://127.0.0.1:5000/api/search?q=jadwal
```

---

## 🔧 Konfigurasi IP (Akses Jaringan)

Agar API bisa diakses dari perangkat lain, gunakan:

```python
app.run(host="0.0.0.0", port=5000, debug=True)
```

---

## ⚠️ Troubleshooting

### ❌ API tidak aktif

* Pastikan `api_server.py` sudah dijalankan

### ❌ Module tidak ditemukan

```
pip install flask scikit-learn requests
```

### ❌ Tidak bisa akses dari HP

* Pastikan satu jaringan
* Matikan firewall sementara

---

## 📈 Pengembangan Selanjutnya

* Integrasi database (MySQL)
* Upgrade AI (Machine Learning lebih canggih)
* Web-based chatbot
* Deploy ke internet (hosting)

---

## 👨‍💻 Developer

Proyek ini dikembangkan oleh mahasiswa sebagai tugas pengembangan sistem chatbot kampus.

---

## 📄 Lisensi

Proyek ini bebas digunakan untuk pembelajaran dan pengembangan.
