# Sistem Prediksi Kualitas Air Menggunakan Fuzzy Logic Berbasis Web Django

## Masalah yang Diselesaikan

Kualitas air merupakan salah satu faktor penting yang perlu diperhatikan untuk menentukan kelayakan air dalam penggunaannya. Penilaian kualitas air umumnya melibatkan beberapa parameter fisik dan kimia yang perlu dianalisis secara bersamaan.

Proyek ini bertujuan untuk mengembangkan aplikasi web yang dapat membantu melakukan prediksi kualitas air berdasarkan beberapa parameter menggunakan metode **Fuzzy Logic Mamdani**. Sistem dirancang untuk mengolah nilai parameter air menjadi skor kualitas dan kategori kondisi air sehingga proses analisis dapat dilakukan secara lebih terstruktur.

## Dataset

Dataset yang digunakan adalah **Water Potability Dataset** yang diperoleh dari Kaggle.

**Sumber dataset:**  
https://www.kaggle.com/datasets/adityakadiwal/water-potability

Dataset berisi 3.276 data dengan 10 kolom yang mencakup karakteristik kualitas air dan label kelayakan air.

Parameter yang digunakan dalam sistem fuzzy:

- **pH** — tingkat keasaman atau kebasaan air.
- **Turbidity** — tingkat kekeruhan air.
- **Solids** — jumlah padatan terlarut dalam air.

Dataset memiliki beberapa nilai kosong (_missing values_) yang ditangani menggunakan metode imputasi median sebelum proses evaluasi dilakukan.

Target dataset:

| Nilai | Keterangan  |
| ----- | ----------- |
| 0     | Tidak layak |
| 1     | Layak       |

## Metode

Metode yang digunakan dalam sistem adalah **Fuzzy Logic Mamdani** dengan tahapan sebagai berikut:

1. **Fuzzifikasi** — mengubah nilai input numerik menjadi derajat keanggotaan fuzzy.
2. **Pembentukan aturan fuzzy (Rule Base)** — menggunakan aturan IF-THEN untuk menentukan kondisi kualitas air berdasarkan kombinasi parameter pH, Turbidity, dan Solids.
3. **Inferensi fuzzy** — menggunakan operator MIN untuk AND dan MAX untuk agregasi hasil aturan.
4. **Defuzzifikasi** — menggunakan metode Centroid untuk menghasilkan nilai skor kualitas air.
5. **Klasifikasi hasil** — skor fuzzy digunakan untuk menentukan kategori kualitas air dan prediksi kelayakannya.

### Kategori Kualitas Air

| Kategori | Interpretasi                              |
| -------- | ----------------------------------------- |
| Buruk    | Kualitas air berada pada kondisi buruk    |
| Sedang   | Kualitas air berada pada kondisi menengah |
| Baik     | Kualitas air berada pada kondisi baik     |

Sistem menghasilkan skor kualitas air dalam rentang 0–100 dan menggunakan threshold 70 untuk klasifikasi kelayakan biner.

## Hasil & Evaluasi

Evaluasi dilakukan menggunakan pembagian dataset dengan rasio 80:20 dan `random_state=42`, sehingga menghasilkan 2.620 data pengembangan dan 656 data pengujian.

| Metrik     |  Hasil |
| ---------- | -----: |
| Accuracy   | 57,47% |
| Precision  | 38,38% |
| Recall     | 14,84% |
| F1-Score   | 21,41% |
| Data benar |    377 |
| Data salah |    279 |

Hasil evaluasi menunjukkan bahwa model masih memiliki performa yang terbatas dalam memprediksi kelayakan air berdasarkan label dataset. Oleh karena itu, model masih memerlukan pengembangan lebih lanjut, terutama pada penyempurnaan membership function, rule base, dan threshold klasifikasi.

## Cara Mengakses Aplikasi

Terdapat dua cara untuk mengakses aplikasi Water Quality:

### 1. Akses Melalui Website

Aplikasi dapat diakses secara langsung melalui browser tanpa perlu melakukan instalasi atau konfigurasi lingkungan lokal.

**Link Aplikasi:** https://water-quality-lemon.vercel.app/

### 2. Clone Repository (Lokal)

Jika ingin menjalankan aplikasi secara lokal, ikuti langkah-langkah berikut.

**1. Clone Repository**

```bash
git clone https://github.com/DetaADK/water-quality.git
cd water-quality
```

**2. Membuat Virtual Environment**

```bash
python3 -m venv .venv
```

**3. Mengaktifkan Virtual Environment**

Linux / Ubuntu:

```bash
source .venv/bin/activate
```

**4. Menginstal Dependencies**

```bash
pip install -r requirements.txt
```

**5. Menjalankan Migrasi Database**

```bash
python manage.py migrate
```

**6. Menjalankan Aplikasi**

```bash
python manage.py runserver
```

Aplikasi dapat diakses melalui browser pada alamat:

```text
http://127.0.0.1:8000/
```

## Fitur Aplikasi

- **Manual Prediction** — melakukan prediksi kualitas air berdasarkan input parameter pH, Turbidity, dan Solids.
- **Dataset Evaluation** — melakukan evaluasi sistem menggunakan dataset serta menampilkan hasil prediksi dan perbandingan terhadap label aktual.
- **Evaluation Metrics** — menampilkan hasil evaluasi berupa Accuracy, Precision, Recall, F1-Score, dan Confusion Matrix.

## Refleksi Singkat

Proyek ini memberikan pemahaman mengenai penerapan Fuzzy Logic Mamdani dalam sistem prediksi berbasis web, mulai dari pengolahan dataset, pembentukan membership function, penyusunan rule base, proses inferensi, hingga evaluasi sistem.

Hasil evaluasi menunjukkan bahwa penerapan Fuzzy Logic masih memiliki keterbatasan dalam menghasilkan prediksi yang sesuai dengan label aktual dataset. Hal ini menjadi bahan pengembangan selanjutnya untuk meningkatkan kualitas aturan fuzzy dan performa klasifikasi.

Sistem ini merupakan prototype penelitian dan tidak dapat digunakan sebagai pengganti pengujian kualitas air secara laboratoris.
