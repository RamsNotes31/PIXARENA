# =================================================================
# SCRIPT PREPROCESSING DATA GAME (LOOKER STUDIO READY) - ENHANCED
# Menangani: Missing Values, Outliers, Scaling, Binning, Genre Grouping, 
#            Developer Metrics, & Global Ranking
# =================================================================

import pandas as pd
import numpy as np
from datetime import datetime
from google.colab import files

# --- STEP 1: Upload File ---
print("=" * 60)
print("📁 STEP 1: UPLOAD DATASET")
print("=" * 60)
print("Silakan unggah file dataset Game Anda (CSV):")
uploaded = files.upload()
file_name = list(uploaded.keys())[0]

# Membaca data
df = pd.read_csv(file_name)
print(f"\n✅ File '{file_name}' berhasil dimuat!")
print(f"📊 Ukuran awal: {df.shape[0]} baris, {df.shape[1]} kolom")

# --- STEP 2: Standardize Column Names ---
print("\n" + "=" * 60)
print("📝 STEP 2: STANDARDISASI NAMA KOLOM")
print("=" * 60)

# Rename kolom ke lowercase dengan underscore
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print(f"Kolom setelah standarisasi: {list(df.columns)}")

# =================================================================
# --- STEP 3: HANDLING MISSING VALUES ---
# =================================================================
print("\n" + "=" * 60)
print("🔍 STEP 3: HANDLING MISSING VALUES")
print("=" * 60)

# 3.1 Identifikasi missing values
print("\n📋 Jumlah Missing Values per Kolom (SEBELUM):")
missing_before = df.isnull().sum()
print(missing_before[missing_before > 0] if missing_before.sum() > 0 else "Tidak ada missing values!")

# 3.2 Strategi penanganan missing values
# - Kolom numerik (rating): Imputasi dengan MEDIAN (lebih robust terhadap outliers)
# - Kolom kategorikal (genre, developer): Imputasi dengan MODE atau "Unknown"

# Identifikasi kolom numerik dan kategorikal
numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
categorical_cols = df.select_dtypes(include=['object']).columns.tolist()

print(f"\n📊 Kolom Numerik: {numeric_cols}")
print(f"📊 Kolom Kategorikal: {categorical_cols}")

# 3.3 Imputasi kolom numerik dengan MEDIAN
for col in numeric_cols:
    if df[col].isnull().sum() > 0:
        median_val = df[col].median()
        df[col].fillna(median_val, inplace=True)
        print(f"   ➤ '{col}': Diisi dengan median = {median_val}")

# 3.4 Imputasi kolom kategorikal
for col in categorical_cols:
    if df[col].isnull().sum() > 0:
        # Untuk kolom krusial seperti genre dan developer, gunakan "Unknown"
        if col in ['genre', 'developer']:
            df[col].fillna('Unknown', inplace=True)
            print(f"   ➤ '{col}': Diisi dengan 'Unknown'")
        else:
            # Untuk kolom lain, gunakan mode (nilai yang paling sering muncul)
            mode_val = df[col].mode()[0] if not df[col].mode().empty else 'Unknown'
            df[col].fillna(mode_val, inplace=True)
            print(f"   ➤ '{col}': Diisi dengan mode = '{mode_val}'")

# 3.5 Hapus baris yang masih memiliki missing values pada kolom krusial
crucial_cols = ['rating', 'genre', 'developer']
existing_crucial = [col for col in crucial_cols if col in df.columns]
rows_before = len(df)
df = df.dropna(subset=existing_crucial)
rows_after = len(df)
if rows_before != rows_after:
    print(f"\n⚠️  {rows_before - rows_after} baris dihapus karena missing values pada kolom krusial")

# 3.6 Verifikasi
print("\n📋 Jumlah Missing Values per Kolom (SESUDAH):")
missing_after = df.isnull().sum()
print(missing_after[missing_after > 0] if missing_after.sum() > 0 else "✅ Tidak ada missing values!")

# =================================================================
# --- STEP 4: HANDLING OUTLIERS ---
# =================================================================
print("\n" + "=" * 60)
print("📊 STEP 4: HANDLING OUTLIERS (IQR METHOD)")
print("=" * 60)

# 4.1 Fungsi untuk deteksi outliers dengan IQR
def detect_outliers_iqr(data, column):
    """Deteksi outliers menggunakan Interquartile Range (IQR) method"""
    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    
    outliers = data[(data[column] < lower_bound) | (data[column] > upper_bound)]
    return outliers, lower_bound, upper_bound, Q1, Q3, IQR

# 4.2 Fungsi untuk handling outliers dengan capping (Winsorization)
def cap_outliers(data, column, lower_bound, upper_bound):
    """Cap outliers ke batas IQR (Winsorization)"""
    data[column] = data[column].clip(lower=lower_bound, upper=upper_bound)
    return data

# 4.3 Deteksi dan handle outliers pada kolom 'rating'
if 'rating' in df.columns:
    print("\n🔍 Analisis Outliers pada kolom 'rating':")
    
    # Deteksi outliers
    outliers, lower, upper, Q1, Q3, IQR = detect_outliers_iqr(df, 'rating')
    
    print(f"   ➤ Q1 (25%): {Q1:.2f}")
    print(f"   ➤ Q3 (75%): {Q3:.2f}")
    print(f"   ➤ IQR: {IQR:.2f}")
    print(f"   ➤ Lower Bound: {lower:.2f}")
    print(f"   ➤ Upper Bound: {upper:.2f}")
    print(f"   ➤ Jumlah Outliers: {len(outliers)}")
    
    if len(outliers) > 0:
        print(f"\n📋 Data Outliers:")
        print(outliers[['game_name', 'rating']].to_string() if 'game_name' in df.columns else outliers[['rating']])
        
        # Capping outliers
        df = cap_outliers(df, 'rating', lower, upper)
        print(f"\n✅ Outliers telah di-cap ke rentang [{lower:.2f}, {upper:.2f}]")
    else:
        print("\n✅ Tidak ada outliers terdeteksi!")

# 4.4 Simpan informasi outliers handling
df['Outlier_Flag'] = 'Normal'

# =================================================================
# --- STEP 5: DATA SCALING ---
# =================================================================
print("\n" + "=" * 60)
print("📏 STEP 5: DATA SCALING")
print("=" * 60)

# 5.1 Min-Max Scaling (Normalisasi ke rentang 0-1)
def min_max_scale(data, column):
    """Normalisasi data ke rentang 0-1"""
    min_val = data[column].min()
    max_val = data[column].max()
    if max_val - min_val == 0:
        return 0.5  # Jika semua nilai sama
    return (data[column] - min_val) / (max_val - min_val)

# 5.2 Z-Score Standardization (Mean=0, Std=1)
def z_score_scale(data, column):
    """Standardisasi data ke Z-Score (mean=0, std=1)"""
    mean_val = data[column].mean()
    std_val = data[column].std()
    if std_val == 0:
        return 0  # Jika semua nilai sama
    return (data[column] - mean_val) / std_val

# 5.3 Terapkan scaling pada kolom 'rating'
if 'rating' in df.columns:
    # Min-Max Scaling (0-1)
    df['Rating_Normalized'] = min_max_scale(df, 'rating')
    print(f"✅ 'Rating_Normalized' dibuat (Min-Max Scaling, rentang 0-1)")
    print(f"   ➤ Min: {df['Rating_Normalized'].min():.4f}")
    print(f"   ➤ Max: {df['Rating_Normalized'].max():.4f}")
    
    # Z-Score Standardization
    df['Rating_Standardized'] = z_score_scale(df, 'rating')
    print(f"\n✅ 'Rating_Standardized' dibuat (Z-Score, mean≈0, std≈1)")
    print(f"   ➤ Mean: {df['Rating_Standardized'].mean():.4f}")
    print(f"   ➤ Std: {df['Rating_Standardized'].std():.4f}")
    
    # Scaling ke rentang 0-100 (untuk visualisasi)
    df['Rating_Score_100'] = (df['Rating_Normalized'] * 100).round(2)
    print(f"\n✅ 'Rating_Score_100' dibuat (Scaling ke rentang 0-100)")

# =================================================================
# --- STEP 6: CLEANING & STANDARDIZING TEXT ---
# =================================================================
print("\n" + "=" * 60)
print("🧹 STEP 6: CLEANING & STANDARDIZING TEXT")
print("=" * 60)

# Menyamakan format teks
if 'genre' in df.columns:
    df['genre'] = df['genre'].str.strip().str.title()
    print("✅ Kolom 'genre' distandardisasi (Title Case)")

if 'developer' in df.columns:
    df['developer'] = df['developer'].str.strip()
    print("✅ Kolom 'developer' distandardisasi (Trimmed)")

if 'game_name' in df.columns:
    df['game_name'] = df['game_name'].str.strip()
    print("✅ Kolom 'game_name' distandardisasi (Trimmed)")

# =================================================================
# --- STEP 7: BINNING/KATEGORISASI RATING ---
# =================================================================
print("\n" + "=" * 60)
print("📦 STEP 7: BINNING/KATEGORISASI RATING")
print("=" * 60)

def categorize_rating(r):
    """Kategorisasi rating ke dalam kelompok"""
    if r >= 4.5:
        return '1. Top Rated (≥4.5)'
    elif r >= 4.0:
        return '2. Good (4.0 - 4.4)'
    elif r >= 3.0:
        return '3. Average (3.0 - 3.9)'
    else:
        return '4. Below Average (<3.0)'

if 'rating' in df.columns:
    df['Rating_Category'] = df['rating'].apply(categorize_rating)
    print("✅ Kolom 'Rating_Category' dibuat")
    print("\n📊 Distribusi Rating Category:")
    print(df['Rating_Category'].value_counts().sort_index())

# =================================================================
# --- STEP 8: GENRE GROUPING (HANDLING HIGH CARDINALITY) ---
# =================================================================
print("\n" + "=" * 60)
print("🏷️ STEP 8: GENRE GROUPING")
print("=" * 60)

if 'genre' in df.columns:
    # Mengambil 10 genre terbanyak
    top_10_genres = df['genre'].value_counts().nlargest(10).index.tolist()
    df['Genre_Cleaned'] = df['genre'].apply(lambda x: x if x in top_10_genres else 'Others')
    
    print("✅ Kolom 'Genre_Cleaned' dibuat (Top 10 + Others)")
    print(f"\n📊 Top 10 Genre: {top_10_genres}")
    print("\n📊 Distribusi Genre Cleaned:")
    print(df['Genre_Cleaned'].value_counts())

# =================================================================
# --- STEP 9: DEVELOPER PERFORMANCE METRICS ---
# =================================================================
print("\n" + "=" * 60)
print("👨‍💻 STEP 9: DEVELOPER PERFORMANCE METRICS")
print("=" * 60)

if 'developer' in df.columns and 'rating' in df.columns:
    # Menghitung statistik per developer
    dev_stats = df.groupby('developer')['rating'].agg(['mean', 'count', 'std', 'min', 'max']).reset_index()
    dev_stats.columns = ['developer', 'Dev_Avg_Rating', 'Dev_Game_Count', 'Dev_Rating_Std', 'Dev_Min_Rating', 'Dev_Max_Rating']
    
    # Membulatkan nilai
    dev_stats['Dev_Avg_Rating'] = dev_stats['Dev_Avg_Rating'].round(2)
    dev_stats['Dev_Rating_Std'] = dev_stats['Dev_Rating_Std'].fillna(0).round(2)
    dev_stats['Dev_Min_Rating'] = dev_stats['Dev_Min_Rating'].round(2)
    dev_stats['Dev_Max_Rating'] = dev_stats['Dev_Max_Rating'].round(2)
    
    # Merge ke tabel utama
    df = df.merge(dev_stats, on='developer', how='left')
    print("✅ Kolom Developer Metrics ditambahkan:")
    print("   ➤ Dev_Avg_Rating, Dev_Game_Count, Dev_Rating_Std, Dev_Min_Rating, Dev_Max_Rating")
    
    # Developer Tier Classification
    def classify_developer_tier(count):
        if count >= 5:
            return 'AAA Publisher'
        elif count >= 3:
            return 'Mid-Tier Publisher'
        else:
            return 'Indie Developer'
    
    df['Developer_Tier'] = df['Dev_Game_Count'].apply(classify_developer_tier)
    print("\n✅ Kolom 'Developer_Tier' dibuat")
    print("\n📊 Distribusi Developer Tier:")
    print(df['Developer_Tier'].value_counts())

# =================================================================
# --- STEP 10: GENRE POPULARITY SCORE ---
# =================================================================
print("\n" + "=" * 60)
print("🔥 STEP 10: GENRE POPULARITY SCORE")
print("=" * 60)

if 'genre' in df.columns:
    genre_popularity = df['genre'].value_counts()
    df['Genre_Popularity_Score'] = df['genre'].map(genre_popularity)
    print("✅ Kolom 'Genre_Popularity_Score' dibuat")

# =================================================================
# --- STEP 11: GLOBAL RANKING ---
# =================================================================
print("\n" + "=" * 60)
print("🏆 STEP 11: GLOBAL RANKING")
print("=" * 60)

if 'rating' in df.columns:
    # Ranking berdasarkan rating (1 = tertinggi)
    df['Global_Rank'] = df['rating'].rank(ascending=False, method='min').astype(int)
    print("✅ Kolom 'Global_Rank' dibuat (1 = rating tertinggi)")
    
    # Percentile ranking
    df['Rating_Percentile'] = df['rating'].rank(pct=True).round(4) * 100
    print("✅ Kolom 'Rating_Percentile' dibuat")

# =================================================================
# --- STEP 12: TIMESTAMP FOR LOOKER ---
# =================================================================
print("\n" + "=" * 60)
print("📅 STEP 12: TIMESTAMP FOR LOOKER STUDIO")
print("=" * 60)

df['Data_Snapshot_Date'] = datetime.now().strftime('%Y-%m-%d')
df['Data_Snapshot_DateTime'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
print(f"✅ Timestamp ditambahkan: {df['Data_Snapshot_DateTime'].iloc[0]}")

# =================================================================
# --- STEP 13: FINAL DATA SUMMARY ---
# =================================================================
print("\n" + "=" * 60)
print("📊 STEP 13: RINGKASAN DATA FINAL")
print("=" * 60)

print(f"\n📈 Statistik Deskriptif (Kolom Numerik):")
print(df.describe().round(2).to_string())

print(f"\n📋 Informasi Dataset:")
print(f"   ➤ Jumlah Baris: {df.shape[0]}")
print(f"   ➤ Jumlah Kolom: {df.shape[1]}")
print(f"\n📋 Daftar Kolom Final:")
for i, col in enumerate(df.columns, 1):
    print(f"   {i:2}. {col}")

# =================================================================
# --- STEP 14: EXPORT & DOWNLOAD ---
# =================================================================
print("\n" + "=" * 60)
print("💾 STEP 14: EXPORT & DOWNLOAD")
print("=" * 60)

output_name = "game_ratings_preprocessed_final.csv"
df.to_csv(output_name, index=False)

print(f"\n✅ File berhasil disimpan: '{output_name}'")
print(f"📊 Ukuran final: {df.shape[0]} baris, {df.shape[1]} kolom")

# Kolom baru yang ditambahkan
new_columns = [
    'Rating_Normalized', 'Rating_Standardized', 'Rating_Score_100',
    'Rating_Category', 'Genre_Cleaned', 'Dev_Avg_Rating', 'Dev_Game_Count',
    'Dev_Rating_Std', 'Dev_Min_Rating', 'Dev_Max_Rating', 'Developer_Tier',
    'Genre_Popularity_Score', 'Global_Rank', 'Rating_Percentile',
    'Outlier_Flag', 'Data_Snapshot_Date', 'Data_Snapshot_DateTime'
]

print(f"\n📋 Kolom Baru yang Ditambahkan:")
for col in new_columns:
    if col in df.columns:
        print(f"   ✓ {col}")

print("\n" + "=" * 60)
print("🎉 PREPROCESSING SELESAI!")
print("=" * 60)

# Download file hasil olahan
files.download(output_name)

# Menampilkan 10 data teratas sebagai preview
print("\n📊 Preview Data (Top 10 berdasarkan Rating):")
display_cols = ['game_name', 'rating', 'Rating_Normalized', 'Rating_Standardized', 
                'Rating_Category', 'Genre_Cleaned', 'Developer_Tier', 'Global_Rank']
existing_display_cols = [col for col in display_cols if col in df.columns]
df.sort_values('Global_Rank')[existing_display_cols].head(10)
