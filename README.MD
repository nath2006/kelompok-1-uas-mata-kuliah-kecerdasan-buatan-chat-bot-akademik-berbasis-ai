# Chatbot Layanan Akademik Berbasis AI

## Deskripsi Proyek
Chatbot Layanan Akademik merupakan aplikasi berbasis web yang dikembangkan menggunakan **Python dan Flask** dengan pendekatan **Artificial Intelligence (AI)**, khususnya **Natural Language Processing (NLP)**.  
Aplikasi ini bertujuan untuk membantu mahasiswa dalam memperoleh informasi akademik secara cepat dan interaktif, seperti jadwal pengisian KRS, prosedur pengisian KRS, syarat skripsi, jadwal ujian, cuti kuliah, biaya kuliah, serta kontak bagian akademik.

Chatbot bekerja dengan cara **mengklasifikasikan intent (maksud)** dari pertanyaan pengguna, kemudian menampilkan jawaban yang sesuai berdasarkan data akademik yang telah disediakan.

---

## Fitur Utama
- Tanya jawab otomatis layanan akademik
- Klasifikasi intent pertanyaan menggunakan Machine Learning
- Antarmuka web sederhana dan interaktif
- Respons cepat dan konsisten
- Mudah dikembangkan dan diperluas

---

## Teknologi yang Digunakan
- **Bahasa Pemrograman**: Python 3.11
- **Framework Web**: Flask
- **Machine Learning**: Scikit-learn
- **Natural Language Processing**: NLP dasar (Text Classification)
- **Frontend**: HTML, CSS
- **Penyimpanan Data**: JSON & CSV

---

## Struktur Folder Proyek
```
project/
│
├── app.py
├── train_model.py
├── requirement.txt
│
├── data/
│   ├── academic_data.json
│   └── dataset_intent.csv
│
├── model/
│   └── intent_model.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── .venv/
```

---

## Instalasi dan Menjalankan Program

### 1️⃣ Clone atau Unduh Proyek
```bash
git clone https://github.com/nath2006/kelompok-1-uas-mata-kuliah-kecerdasan-buatan-chat-bot-akademik-berbasis-ai.git
cd project
```

---

###  Buat dan Aktifkan Virtual Environment (Opsional)
**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

### Install Dependency
```bash
pip install -r requirement.txt
```

---

### Melatih Model AI
```bash
python train_model.py
```

---

### Menjalankan Aplikasi
```bash
python app.py
```

Buka browser dan akses:
```
http://127.0.0.1:5000
```

---

## Contoh Pertanyaan
- Kapan bisa ambil KRS?
- Bagaimana cara mengisi KRS?
- Apa syarat mengambil skripsi?
- Kapan UTS dimulai?
- Bagaimana cara cuti kuliah?
- Berapa biaya kuliah?
- Kontak bagian akademik

---

## Pengembangan Selanjutnya
- Penambahan dataset intent
- Integrasi database akademik
- Model NLP berbasis Deep Learning

---

## Pengembang
Kelompok 1 Mata Kuliah Kecerdasan Buatan Insitut Teknologi Tangerang Selatan 

---

## Lisensi
Digunakan untuk keperluan akademik dan pembelajaran.

## Preview
<img src="./preview-app.jpeg" />
