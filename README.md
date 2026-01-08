# 🕹️ PIXEL ARENA - Game Ratings Analytics

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python" alt="Python">
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">
  <img src="https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white" alt="Chart.js">
</p>

<p align="center">
  <b>Preprocessing Data Game Ratings & Dashboard Visualisasi Interaktif</b>
</p>

---

## 📖 Deskripsi Project

**PIXEL ARENA** adalah project analisis data game ratings yang terdiri dari dua komponen utama:

1. **Script Preprocessing (Python/Google Colab)** - Melakukan pembersihan dan transformasi data mentah
2. **Dashboard Web Interaktif** - Menampilkan visualisasi data dengan tema gaming yang colorful

Project ini mendemonstrasikan teknik preprocessing data yang umum dalam data science, termasuk:

- Handling Missing Values
- Handling Outliers (IQR Method)
- Data Scaling (Min-Max & Z-Score)
- Feature Engineering

---

## ✨ Fitur Utama

### 🐍 Preprocessing (Google Colab)

| Fitur                   | Deskripsi                                               |
| ----------------------- | ------------------------------------------------------- |
| Missing Values Handling | Imputasi dengan Median (numerik) dan Mode (kategorikal) |
| Outlier Detection       | Deteksi outlier menggunakan metode IQR                  |
| Outlier Handling        | Capping/Winsorization untuk menangani nilai ekstrem     |
| Min-Max Scaling         | Normalisasi data ke rentang 0-1                         |
| Z-Score Scaling         | Standardisasi data (mean=0, std=1)                      |
| Rating Binning          | Kategorisasi rating menjadi 4 kelompok                  |
| Genre Grouping          | Pengelompokan genre (Top 10 + Others)                   |
| Developer Metrics       | Statistik performa per developer                        |
| Global Ranking          | Peringkat game berdasarkan rating                       |

### 🌐 Dashboard Web

| Fitur             | Deskripsi                                                               |
| ----------------- | ----------------------------------------------------------------------- |
| Filter Panel      | Filter berdasarkan Genre, Tier, Rating, dan Search                      |
| KPI Cards         | 5 metrik utama (Total Games, Avg Rating, Top Rated, Developers, Genres) |
| Bar Chart         | Distribusi game per genre                                               |
| Doughnut Chart    | Distribusi kategori rating                                              |
| Polar Chart       | Distribusi developer tier                                               |
| Horizontal Bar    | Top 10 game dengan rating tertinggi                                     |
| Data Table        | Leaderboard dengan sorting dan pagination                               |
| Responsive Design | Tampilan optimal di desktop dan mobile                                  |

---

## 📁 Struktur Project

```
Jokiml/
├── 📄 README.md                           # Dokumentasi project
├── 📄 PENJELASAN_PPT.md                   # Materi untuk presentasi PowerPoint
├── 📄 ratings.csv                         # Dataset mentah (input)
├── 📄 game_ratings_preprocessed_final.csv # Dataset hasil preprocessing (output)
├── 🐍 preprocessing_game_enhanced.py      # Script preprocessing Python
│
└── 📂 dashboard/                          # Folder dashboard web
    ├── 📄 index.html                      # Halaman utama dashboard
    ├── 🎨 styles.css                      # Styling dengan tema gaming
    └── 📜 app.js                          # Logika JavaScript & Chart.js
```

---

## 🚀 Cara Menjalankan

### 1️⃣ Preprocessing di Google Colab

1. Buka [Google Colab](https://colab.research.google.com/)
2. Buat notebook baru
3. Copy-paste isi file `preprocessing_game_enhanced.py`
4. Jalankan semua cell
5. Upload file `ratings.csv` saat diminta
6. File `game_ratings_preprocessed_final.csv` akan otomatis ter-download

### 2️⃣ Menjalankan Dashboard Web

**Opsi A: Menggunakan Local Server (Laragon/XAMPP)**

```
1. Pastikan folder project berada di folder www (misalnya: C:\laragon\www\Jokiml)
2. Jalankan Laragon/XAMPP
3. Buka browser dan akses: http://localhost/Jokiml/dashboard/
```

**Opsi B: Langsung Buka File**

```
1. Buka file dashboard/index.html menggunakan browser
2. Catatan: Beberapa fitur mungkin tidak berfungsi karena CORS policy
```

---

## 📊 Dataset

### Input: `ratings.csv`

| Kolom     | Tipe   | Deskripsi          |
| --------- | ------ | ------------------ |
| Game Name | String | Nama game          |
| Developer | String | Nama pengembang    |
| Genre     | String | Kategori game      |
| Rating    | Float  | Nilai rating (1-5) |

### Output: `game_ratings_preprocessed_final.csv`

| Kolom Baru             | Tipe    | Deskripsi                        |
| ---------------------- | ------- | -------------------------------- |
| Rating_Normalized      | Float   | Rating dalam skala 0-1           |
| Rating_Standardized    | Float   | Rating Z-Score                   |
| Rating_Score_100       | Float   | Rating dalam skala 0-100         |
| Rating_Category        | String  | Kategori rating                  |
| Genre_Cleaned          | String  | Genre yang sudah dikelompokkan   |
| Dev_Avg_Rating         | Float   | Rata-rata rating developer       |
| Dev_Game_Count         | Integer | Jumlah game per developer        |
| Dev_Rating_Std         | Float   | Standar deviasi rating developer |
| Developer_Tier         | String  | Klasifikasi tier developer       |
| Genre_Popularity_Score | Integer | Skor popularitas genre           |
| Global_Rank            | Integer | Peringkat global game            |
| Rating_Percentile      | Float   | Persentil rating                 |
| Outlier_Flag           | String  | Status outlier                   |
| Data_Snapshot_Date     | Date    | Tanggal preprocessing            |

---

## 🛠️ Teknologi yang Digunakan

### Backend/Preprocessing

- **Python 3.x** - Bahasa pemrograman utama
- **Pandas** - Manipulasi data
- **NumPy** - Operasi numerik
- **Google Colab** - Environment cloud untuk menjalankan Python

### Frontend/Dashboard

- **HTML5** - Struktur halaman
- **CSS3** - Styling dengan custom gaming theme
- **JavaScript (ES6)** - Logika interaktif
- **Chart.js** - Library untuk visualisasi chart
- **Font Awesome** - Icon library
- **Google Fonts** - Bungee, Fredoka, Rubik

---

## 🎨 Desain Dashboard

### Tema: Gaming Colorful

- **Warna Utama:** Orange, Blue, Yellow, Purple, Green
- **Style:** Pastel gradients, rounded corners, shadows
- **Font:** Bungee (judul), Fredoka (heading), Rubik (body)
- **Icons:** Emoji-based (🎮 ⭐ 🏆 👨‍💻 🧩)

### Fitur Visual

- Background pattern dengan gradasi
- Cards dengan hover effects
- Animated logo (bouncing)
- Gradient headers
- Badge visual untuk rank dan tier

---

## 📈 Teknik Preprocessing

### 1. Handling Missing Values

```python
# Numerik: Imputasi dengan Median
df['rating'].fillna(df['rating'].median(), inplace=True)

# Kategorikal: Imputasi dengan "Unknown"
df['genre'].fillna('Unknown', inplace=True)
```

### 2. Handling Outliers (IQR)

```python
Q1 = df['rating'].quantile(0.25)
Q3 = df['rating'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

# Capping
df['rating'] = df['rating'].clip(lower=lower, upper=upper)
```

### 3. Data Scaling

```python
# Min-Max Normalization
df['Rating_Normalized'] = (df['rating'] - df['rating'].min()) / (df['rating'].max() - df['rating'].min())

# Z-Score Standardization
df['Rating_Standardized'] = (df['rating'] - df['rating'].mean()) / df['rating'].std()
```

---

## 📋 To-Do / Pengembangan Selanjutnya

- [ ] Export chart sebagai gambar
- [ ] Dark mode toggle
- [ ] Tambah filter tanggal
- [ ] Integrasi dengan database
- [ ] API endpoint untuk data
- [ ] Multi-language support

---

## 👤 Author

**Project:** Game Ratings Analytics  
**Dashboard:** PIXEL ARENA - Game Stats Hub  
**Tahun:** 2026

---

## 📄 License

Project ini dibuat untuk keperluan pembelajaran dan demonstrasi teknik preprocessing data serta visualisasi web.

---

<p align="center">
  Made with ❤️ and 🎮
</p>
