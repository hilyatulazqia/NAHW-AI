# Tanya Nahwu - Chatbot Pembelajaran Kaidah Bahasa Arab Tingkat Pemula

Proyek ini diajukan untuk memenuhi Ujian Akhir Semester (UAS) pada Program Studi Pendidikan Bahasa Arab (PBA) dalam pemanfaatan teknologi AI sebagai media pembelajaran inovatif.

## 👤 Identitas Mahasiswa
* **Nama:** Hilyatul Azqia
* **NIM:** 1232030139
* **Program Studi:** Pendidikan Bahasa Arab (PBA)

---

## 🤖 Deskripsi Proyek & Spesifikasi
**Tanya Nahwu** adalah chatbot bimbingan belajar yang dirancang khusus untuk memandu pembelajar tingkat Pemula (*Mubtadi'*) dalam memahami kaidah tata bahasa Arab secara terstruktur. Tersedia dalam dua mode: **CLI (Terminal)** dan **Web (Streamlit)**.

* **Maharah/Bidang yang Dipilih:** Nahwu / Sharaf.
* **Alasan Pemilihan & Level:** Bagi pemula, mempelajari Nahwu sering kali dianggap menakutkan karena rumus struktur yang kaku. Tanya Nahwu hadir dengan memadukan dua kiblat kitab terpopuler, yaitu pendekatan teoritis ringkas dari **Matan Al-Ajurrumiyyah** dan pendekatan induktif/contoh kontekstual dari **An-Nahwu al-Wadhih (Jilid 1, 2, & 3)**. Aplikasi ini memberikan ruang tanya jawab interaktif yang dilengkapi harakat jelas dan kuis evaluasi berkala.
* **Layanan API:** Google Gemini API (`gemini-2.0-flash`).

---

## 🌟 Fitur Utama Aplikasi
1. **Persona "Tanya Nahwu":** Guru Nahwu virtual yang komunikatif, menggunakan dalil kitab rujukan, menyajikan contoh berharakat, dan menjelaskan dalam Bahasa Indonesia yang lugas.
2. **Kombinasi Materi Dua Kitab:** Menghubungkan dasar materi Al-Ajurrumiyyah dengan variasi contoh jilid 1-3 An-Nahwu al-Wadhih.
3. **Conversation History:** AI mengingat topik obrolan sebelumnya untuk mengevaluasi jawaban kuis siswa.
4. **Tampilan Web Interaktif:** Antarmuka chat berbasis browser dengan tema hijau & putih yang bersih.
5. **Retry Otomatis:** Aplikasi mencoba ulang otomatis jika server API sedang sibuk.

---

## 📁 Struktur Proyek

```
TANYA NAHW AI/
├── tanyanahwai.py       # Versi CLI (Terminal)
├── streamlit_app.py     # Versi Web (Streamlit)
├── .env                 # Konfigurasi API Key (tidak di-commit)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Cara Instalasi dan Menjalankan Proyek

### Prasyarat
- Python 3.10 atau lebih baru sudah terinstall
- Akun Google dengan API Key Gemini aktif

---

### Langkah 1 — Clone / Download Proyek

Download atau clone repositori ini ke komputer kamu:

```bash
git clone https://github.com/username/tanya-nahwu.git
cd tanya-nahwu
```

Atau cukup download ZIP dan ekstrak ke folder pilihan.

---

### Langkah 2 — Install Dependensi

Buka terminal / PowerShell di folder proyek, lalu jalankan:

```bash
python -m pip install -r requirements.txt
```

Perintah ini akan menginstall:
- `google-genai` — SDK Google Gemini API
- `python-dotenv` — membaca file `.env`
- `streamlit` — framework web app

---

### Langkah 3 — Konfigurasi API Key

1. Buat API Key Gemini gratis di: https://aistudio.google.com/app/apikey
2. Buka file `.env` di folder proyek
3. Isi API key kamu:

```env
GEMINI_API_KEY=isi_api_key_kamu_disini
```

> **Catatan:** Jangan tambahkan spasi atau tanda kutip di sekitar API key.

---

### Langkah 4 — Jalankan Aplikasi

#### 🌐 Versi Web (Streamlit) — Direkomendasikan

```bash
python -m streamlit run streamlit_app.py
```

Browser akan terbuka otomatis di `http://localhost:8501`

#### 💻 Versi CLI (Terminal)

```bash
python tanyanahwai.py
```

---

## ❓ Troubleshooting

| Error | Penyebab | Solusi |
|-------|----------|--------|
| `ModuleNotFoundError` | Dependensi belum terinstall | Jalankan `python -m pip install -r requirements.txt` |
| `API Key belum dikonfigurasi` | File `.env` kosong atau salah format | Pastikan format: `GEMINI_API_KEY=key_kamu` |
| `429 RESOURCE_EXHAUSTED` | Quota API key habis | Buat API key baru di akun Google yang berbeda |
| `503 UNAVAILABLE` | Server Gemini sedang sibuk | Tunggu beberapa saat, aplikasi akan retry otomatis |
| `streamlit: not recognized` | Streamlit belum di PATH | Gunakan `python -m streamlit run streamlit_app.py` |

---

## 📚 Referensi Kitab
- **Matan Al-Ajurrumiyyah** — Ibn Ajurrum (w. 723 H)
- **An-Nahwu al-Wadhih Jilid 1, 2 & 3** — Ali Al-Jarim & Mustafa Amin

---

*Didukung oleh Google Gemini API · UAS Program Studi Pendidikan Bahasa Arab*
