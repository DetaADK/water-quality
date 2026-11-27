import pandas as pd

# Membaca dataset
df = pd.read_csv("dataset/water_potability.csv")

# Menampilkan informasi dasar dataset
print("=== INFORMASI DATASET ===")
print("Jumlah baris:", df.shape[0])
print("Jumlah kolom:", df.shape[1])

print("\n=== NAMA KOLOM ===")
print(df.columns.tolist())

print("\n=== 5 DATA PERTAMA ===")
print(df.head())

print("\n=== INFORMASI DATA ===")
df.info()

print("\n=== STATISTIK DESKRIPTIF ===")
print(df.describe())

print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

print("\n=== DISTRIBUSI POTABILITY ===")
print(df["Potability"].value_counts())

print("\n=== PERSENTASE POTABILITY ===")
print(df["Potability"].value_counts(normalize=True) * 100)


