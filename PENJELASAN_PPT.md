# PENJELASAN PREPROCESSING DATA & DASHBOARD VISUALISASI

## Materi Presentasi PowerPoint - Game Ratings Analytics

---

# SLIDE 1: JUDUL

**Judul:** Preprocessing & Visualisasi Data Game Ratings
**Subtitle:** Menggunakan Python (Google Colab) dan Web Dashboard Interaktif
**Nama Website:** PIXEL ARENA - Game Stats Hub

---

# SLIDE 2: LATAR BELAKANG

## Permasalahan

- Dataset game ratings memiliki berbagai format data yang perlu distandarisasi
- Data mentah tidak dapat langsung dianalisis tanpa proses pembersihan
- Diperlukan visualisasi interaktif untuk memudahkan analisis data

## Tujuan

1. Melakukan preprocessing data menggunakan Python di Google Colab
2. Menerapkan teknik handling missing values, outliers, dan scaling
3. Menampilkan hasil preprocessing dalam dashboard web interaktif

---

# SLIDE 3: DATASET YANG DIGUNAKAN

## File: ratings.csv

| Kolom     | Deskripsi            | Tipe Data |
| --------- | -------------------- | --------- |
| Game Name | Nama game            | String    |
| Developer | Nama pengembang game | String    |
| Genre     | Kategori/jenis game  | String    |
| Rating    | Nilai rating (1-5)   | Float     |

## Statistik Dataset

- **Total Data:** 102 game
- **Total Developer:** 81 perusahaan
- **Total Genre:** 24 kategori
- **Rentang Rating:** 4.1 - 4.9

---

# SLIDE 4: ALUR PREPROCESSING

```
┌─────────────┐    ┌─────────────────┐    ┌──────────────┐    ┌─────────────┐
│   Upload    │ →  │ Handling Missing│ →  │   Handling   │ →  │   Scaling   │
│   Dataset   │    │     Values      │    │   Outliers   │    │    Data     │
└─────────────┘    └─────────────────┘    └──────────────┘    └─────────────┘
                              ↓
┌─────────────┐    ┌─────────────────┐    ┌──────────────┐    ┌─────────────┐
│   Export    │ ←  │    Feature      │ ←  │    Genre     │ ←  │   Binning   │
│    CSV      │    │  Engineering    │    │   Grouping   │    │   Rating    │
└─────────────┘    └─────────────────┘    └──────────────┘    └─────────────┘
```

---

# SLIDE 5: HANDLING MISSING VALUES

## Definisi

Missing values adalah nilai yang hilang atau kosong dalam dataset yang dapat mengganggu proses analisis.

## Teknik yang Digunakan

### 1. Imputasi MEDIAN (untuk data numerik)

```python
median_val = df['rating'].median()
df['rating'].fillna(median_val, inplace=True)
```

**Alasan:** Median lebih robust (tahan) terhadap outliers dibandingkan mean.

### 2. Imputasi MODE atau "Unknown" (untuk data kategorikal)

```python
df['genre'].fillna('Unknown', inplace=True)
df['developer'].fillna('Unknown', inplace=True)
```

**Alasan:** Mode adalah nilai yang paling sering muncul, cocok untuk data kategorikal.

### 3. Penghapusan Baris

```python
df = df.dropna(subset=['rating', 'genre', 'developer'])
```

**Alasan:** Menghapus baris yang masih memiliki missing values pada kolom krusial.

---

# SLIDE 6: HANDLING OUTLIERS

## Definisi

Outliers adalah nilai yang sangat berbeda (ekstrem) dari nilai-nilai lainnya dalam dataset.

## Metode: IQR (Interquartile Range)

### Rumus IQR

```
Q1 = Kuartil 1 (25%)
Q3 = Kuartil 3 (75%)
IQR = Q3 - Q1

Batas Bawah = Q1 - 1.5 × IQR
Batas Atas = Q3 + 1.5 × IQR
```

### Implementasi Python

```python
def detect_outliers_iqr(data, column):
    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    return lower_bound, upper_bound
```

### Teknik Penanganan: Capping (Winsorization)

```python
df['rating'] = df['rating'].clip(lower=lower_bound, upper=upper_bound)
```

**Penjelasan:** Nilai yang melebihi batas akan di-"cap" (dipotong) ke nilai batas.

---

# SLIDE 7: DATA SCALING

## Definisi

Scaling adalah proses mengubah skala data numerik agar berada dalam rentang tertentu tanpa mengubah distribusi data.

## Teknik yang Digunakan

### 1. Min-Max Normalization (Rentang 0-1)

```python
def min_max_scale(data, column):
    min_val = data[column].min()
    max_val = data[column].max()
    return (data[column] - min_val) / (max_val - min_val)

df['Rating_Normalized'] = min_max_scale(df, 'rating')
```

**Rumus:** X_normalized = (X - X_min) / (X_max - X_min)

**Hasil:** Rating_Normalized → nilai antara 0 hingga 1

### 2. Z-Score Standardization (Mean=0, Std=1)

```python
def z_score_scale(data, column):
    mean_val = data[column].mean()
    std_val = data[column].std()
    return (data[column] - mean_val) / std_val

df['Rating_Standardized'] = z_score_scale(df, 'rating')
```

**Rumus:** Z = (X - μ) / σ

**Hasil:** Rating_Standardized → mean ≈ 0, std ≈ 1

### 3. Scaling ke Rentang 0-100

```python
df['Rating_Score_100'] = (df['Rating_Normalized'] * 100).round(2)
```

**Hasil:** Rating_Score_100 → nilai antara 0 hingga 100 (untuk visualisasi)

---

# SLIDE 8: BINNING / KATEGORISASI

## Definisi

Binning adalah teknik mengelompokkan nilai numerik kontinu menjadi kategori diskrit.

## Implementasi Rating Category

```python
def categorize_rating(r):
    if r >= 4.5:
        return '1. Top Rated (≥4.5)'
    elif r >= 4.0:
        return '2. Good (4.0 - 4.4)'
    elif r >= 3.0:
        return '3. Average (3.0 - 3.9)'
    else:
        return '4. Below Average (<3.0)'
```

## Hasil Binning

| Kategori      | Rentang Rating | Jumlah Game |
| ------------- | -------------- | ----------- |
| Top Rated     | ≥ 4.5          | 39          |
| Good          | 4.0 - 4.4      | 62          |
| Average       | 3.0 - 3.9      | 0           |
| Below Average | < 3.0          | 0           |

---

# SLIDE 9: GENRE GROUPING (HIGH CARDINALITY)

## Definisi

High cardinality adalah kondisi di mana kolom memiliki terlalu banyak nilai unik yang dapat mengganggu analisis.

## Solusi: Top-N Grouping

```python
top_10_genres = df['genre'].value_counts().nlargest(10).index
df['Genre_Cleaned'] = df['genre'].apply(
    lambda x: x if x in top_10_genres else 'Others'
)
```

## Top 10 Genre dalam Dataset

| No  | Genre          | Jumlah   |
| --- | -------------- | -------- |
| 1   | Strategy       | 17       |
| 2   | Simulation     | 14       |
| 3   | Puzzle         | 13       |
| 4   | Arcade         | 10       |
| 5   | RPG            | 6        |
| 6   | Racing         | 5        |
| 7   | Action         | 5        |
| 8   | Sports         | 4        |
| 9   | Endless Runner | 4        |
| 10  | Battle Royale  | 3        |
| -   | Others (sisa)  | Digabung |

---

# SLIDE 10: FEATURE ENGINEERING

## Developer Performance Metrics

```python
dev_stats = df.groupby('developer')['rating'].agg([
    'mean', 'count', 'std', 'min', 'max'
]).reset_index()
```

## Kolom Baru yang Dibuat

| Kolom          | Deskripsi                           |
| -------------- | ----------------------------------- |
| Dev_Avg_Rating | Rata-rata rating game per developer |
| Dev_Game_Count | Jumlah game yang dibuat developer   |
| Dev_Rating_Std | Standar deviasi rating developer    |
| Dev_Min_Rating | Rating terendah developer           |
| Dev_Max_Rating | Rating tertinggi developer          |

## Developer Tier Classification

```python
def classify_developer_tier(count):
    if count >= 5:
        return 'AAA Publisher'
    elif count >= 3:
        return 'Mid-Tier Publisher'
    else:
        return 'Indie Developer'
```

## Distribusi Developer Tier

| Tier               | Kriteria  | Jumlah        |
| ------------------ | --------- | ------------- |
| AAA Publisher      | ≥ 5 games | 1 (Supercell) |
| Mid-Tier Publisher | 3-4 games | 4             |
| Indie Developer    | 1-2 games | 76            |

---

# SLIDE 11: KOLOM OUTPUT PREPROCESSING

## Kolom Baru yang Dihasilkan

| No  | Nama Kolom             | Deskripsi                        | Tipe    |
| --- | ---------------------- | -------------------------------- | ------- |
| 1   | Rating_Normalized      | Rating dalam skala 0-1           | Float   |
| 2   | Rating_Standardized    | Rating Z-Score (mean=0, std=1)   | Float   |
| 3   | Rating_Score_100       | Rating dalam skala 0-100         | Float   |
| 4   | Rating_Category        | Kategori rating (binning)        | String  |
| 5   | Genre_Cleaned          | Genre yang sudah dikelompokkan   | String  |
| 6   | Dev_Avg_Rating         | Rata-rata rating developer       | Float   |
| 7   | Dev_Game_Count         | Jumlah game per developer        | Integer |
| 8   | Dev_Rating_Std         | Standar deviasi rating developer | Float   |
| 9   | Developer_Tier         | Klasifikasi tier developer       | String  |
| 10  | Genre_Popularity_Score | Skor popularitas genre           | Integer |
| 11  | Global_Rank            | Peringkat global game            | Integer |
| 12  | Rating_Percentile      | Persentil rating                 | Float   |
| 13  | Outlier_Flag           | Status outlier                   | String  |
| 14  | Data_Snapshot_Date     | Tanggal preprocessing            | Date    |

---

# SLIDE 12: WEBSITE DASHBOARD "PIXEL ARENA"

## Teknologi yang Digunakan

| Komponen          | Teknologi                             |
| ----------------- | ------------------------------------- |
| Struktur          | HTML5                                 |
| Styling           | CSS3 (Custom Gaming Theme)            |
| Interaktivitas    | JavaScript (Vanilla)                  |
| Visualisasi Chart | Chart.js Library                      |
| Icons             | Font Awesome                          |
| Fonts             | Google Fonts (Bungee, Fredoka, Rubik) |

## Fitur Dashboard

### 1. Filter Panel

- Filter berdasarkan Genre
- Filter berdasarkan Developer Tier
- Filter berdasarkan Rating Category
- Pencarian nama game
- Tombol Reset Filter

### 2. KPI Cards (5 Metrik Utama)

- Total Games
- Average Rating
- Top Rated Games
- Total Developers
- Total Genres

### 3. Visualisasi Chart

- **Bar Chart:** Distribusi game per genre
- **Doughnut Chart:** Distribusi kategori rating
- **Polar Area Chart:** Distribusi developer tier
- **Horizontal Bar Chart:** Top 10 game dengan rating tertinggi

### 4. Data Table (Leaderboard)

- Ranking game berdasarkan rating
- Sortable columns (klik header untuk sort)
- Pagination (15 data per halaman)
- Badge visual untuk rank (Gold, Silver, Bronze)
- Score bar untuk visualisasi skor
- Type badge untuk developer tier

---

# SLIDE 13: DESAIN TEMA "PIXEL ARENA"

## Konsep Desain

- Tema: Gaming, Fun, Colorful, Playful
- Warna: Orange, Blue, Yellow, Purple, Green (Pastel Gradients)
- Font: Bungee (judul gaming), Fredoka (semi-heading), Rubik (body)

## Elemen Visual

- Background pattern dengan gradasi warna
- Cards dengan shadow dan rounded corners
- Emoji sebagai ikon (🎮 ⭐ 🏆 👨‍💻 🧩)
- Animasi bouncing pada logo
- Hover effects pada cards dan buttons
- Gradient headers pada setiap section

---

# SLIDE 14: ALUR DATA (PIPELINE)

```
┌──────────────────────────────────────────────────────────────────┐
│                         DATA PIPELINE                             │
├──────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌─────────┐     ┌──────────────┐     ┌───────────────────────┐  │
│  │ ratings │ →   │   Google     │ →   │ game_ratings_         │  │
│  │  .csv   │     │   Colab      │     │ preprocessed_final.csv│  │
│  └─────────┘     │ (Python)     │     └───────────────────────┘  │
│                  └──────────────┘                 │               │
│                                                   ↓               │
│                                    ┌──────────────────────────┐   │
│                                    │     PIXEL ARENA          │   │
│                                    │   Web Dashboard          │   │
│                                    │   (HTML + CSS + JS)      │   │
│                                    └──────────────────────────┘   │
│                                                                   │
└──────────────────────────────────────────────────────────────────┘
```

---

# SLIDE 15: KESIMPULAN

## Preprocessing yang Dilakukan

1. ✅ **Handling Missing Values**

   - Imputasi dengan Median (numerik)
   - Imputasi dengan Mode/"Unknown" (kategorikal)

2. ✅ **Handling Outliers**

   - Deteksi menggunakan metode IQR
   - Penanganan dengan teknik Capping/Winsorization

3. ✅ **Data Scaling**

   - Min-Max Normalization (0-1)
   - Z-Score Standardization (mean=0, std=1)
   - Scaling ke rentang 0-100

4. ✅ **Feature Engineering**
   - Binning rating ke dalam kategori
   - Genre grouping untuk high cardinality
   - Developer performance metrics
   - Global ranking

## Hasil Akhir

- **File Output:** game_ratings_preprocessed_final.csv
- **Kolom Baru:** 14 kolom tambahan
- **Visualisasi:** Dashboard web interaktif "PIXEL ARENA"

---

# SLIDE 16: REFERENSI

## Tools & Libraries

- Python 3.x
- Pandas (Data manipulation)
- NumPy (Numerical operations)
- Google Colab (Cloud environment)
- Chart.js (Visualisasi chart)
- Font Awesome (Icons)

## Teknik Preprocessing

- IQR Method untuk deteksi outliers
- Min-Max Normalization
- Z-Score Standardization
- Binning/Discretization
- Feature Engineering

---

# CATATAN TAMBAHAN

## Cara Menjalankan Project

### 1. Preprocessing di Google Colab

1. Buka Google Colab (colab.research.google.com)
2. Upload file `preprocessing_game_enhanced.py`
3. Jalankan semua cell
4. Upload file `ratings.csv` saat diminta
5. File hasil akan otomatis ter-download

### 2. Menjalankan Dashboard

1. Pastikan file `game_ratings_preprocessed_final.csv` ada di folder yang sama
2. Buka file `dashboard/index.html` di browser
3. Atau akses via localhost: `http://localhost/Jokiml/dashboard/`

---

_Dokumen ini berisi materi untuk presentasi PowerPoint tentang preprocessing data game ratings dan visualisasi dashboard PIXEL ARENA_
