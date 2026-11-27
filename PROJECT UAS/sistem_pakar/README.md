# Aplikasi Faktor Risiko Performa Akademik Siswa

## Masalah yang Diselesaikan

Performa akademik siswa dapat dipengaruhi oleh berbagai faktor, seperti kebiasaan belajar, tingkat kehadiran, nilai ujian sebelumnya, waktu tidur, motivasi belajar, keterlibatan orang tua, serta ketersediaan sumber belajar.

Namun, faktor-faktor tersebut terkadang sulit diidentifikasi secara bersamaan.

Oleh karena itu, dikembangkan **Aplikasi Faktor Risiko Performa Akademik Siswa** yang bertujuan membantu mengidentifikasi faktor-faktor yang berpotensi memengaruhi performa akademik siswa.

Aplikasi ini menggunakan sistem pakar untuk menganalisis data siswa dan menghasilkan tingkat risiko akademik beserta rekomendasi berdasarkan aturan yang telah ditentukan.

## Dataset

- **Nama Dataset:** Student Performance Factors
- **Sumber:** Kaggle – Student Performance Factors
- **File Dataset:** `StudentPerformanceFactors.csv`
- **Jumlah Data:** 6.607 baris
- **Jumlah Atribut:** 20 kolom
- **Lisensi:** Mengacu pada lisensi yang tercantum pada halaman sumber dataset Kaggle.

Dataset digunakan sebagai referensi dalam menentukan faktor-faktor yang dianalisis dan menyusun basis pengetahuan sistem pakar.

Tidak semua atribut dataset digunakan dalam aplikasi. Sistem menggunakan 10 faktor utama yang dimasukkan melalui formulir diagnosis.

## Metode

Metode yang digunakan adalah **Sistem Pakar dengan Forward Chaining**.

Forward Chaining merupakan metode penalaran yang bekerja dari fakta awal untuk menghasilkan kesimpulan berdasarkan aturan yang telah ditentukan.

### Faktor yang Dianalisis

1. Jam belajar per minggu.
2. Kehadiran kelas.
3. Nilai ujian sebelumnya.
4. Jam tidur per malam.
5. Jumlah sesi bimbingan.
6. Keterlibatan orang tua.
7. Akses ke sumber belajar.
8. Tingkat motivasi belajar.
9. Aktivitas ekstrakurikuler.
10. Akses internet.

### Basis Pengetahuan

Sistem menggunakan aturan berbentuk IF–THEN untuk mengidentifikasi faktor risiko.

Aturan risiko yang digunakan berjumlah 8 aturan utama, yaitu:

- R01: Waktu belajar perlu ditingkatkan.
- R02: Kehadiran perlu ditingkatkan.
- R03: Nilai ujian sebelumnya perlu mendapatkan perhatian.
- R04: Waktu tidur perlu diperbaiki.
- R05: Motivasi belajar perlu ditingkatkan.
- R06: Akses sumber belajar perlu ditingkatkan.
- R07: Keterlibatan orang tua perlu ditingkatkan.
- R10: Akses internet perlu diperhatikan.

Selain itu, terdapat aturan pendukung untuk memberikan rekomendasi berdasarkan kondisi siswa.

### Kategori Tingkat Risiko

- Rendah: maksimal 1 indikator risiko.
- Sedang: 2 indikator risiko.
- Tinggi: 3 indikator risiko atau lebih.

Hasil analisis ditampilkan dalam bentuk tingkat risiko, aturan yang aktif, fakta yang diperoleh, dan rekomendasi.

## Hasil dan Evaluasi

Aplikasi berhasil dikembangkan menggunakan Django dan dapat melakukan proses analisis berdasarkan data yang dimasukkan pengguna.

Hasil pengujian sistem dilakukan menggunakan beberapa skenario data siswa untuk memastikan aturan Forward Chaining berjalan sesuai dengan basis pengetahuan.

Evaluasi dilakukan dengan memeriksa:
1. Kesesuaian fakta yang dimasukkan dengan aturan sistem.
2. Ketepatan aturan yang aktif.
3. Kesesuaian jumlah indikator risiko.
4. Kesesuaian kategori tingkat risiko.
5. Kesesuaian rekomendasi yang diberikan.

Sistem ini tidak menggunakan pengukuran akurasi prediksi machine learning karena pendekatan yang digunakan adalah sistem pakar berbasis aturan.

## Cara Menjalankan

### 1. Persyaratan

Pastikan perangkat telah memiliki:
- Python.
- Django.
- Browser web.

### 2. Masuk ke Folder Project

Buka terminal dan jalankan:

```bash
cd "D:\PROJECT UAS\sistem_pakar"
```

### 3. Jalankan Server Django

```bash
python manage.py runserver
```

### 4. Buka Aplikasi

Buka browser dan akses alamat:

```text
http://127.0.0.1:8000/
```

### 5. Proses Diagnosis

1. Buka halaman utama aplikasi.
2. Isi seluruh data siswa pada formulir.
3. Klik tombol **Proses Diagnosis**.
4. Sistem akan menganalisis data menggunakan Forward Chaining.
5. Hasil diagnosis dan rekomendasi akan ditampilkan pada halaman hasil.

## Teknologi yang Digunakan

- **Bahasa Pemrograman:** Python
- **Framework Web:** Django
- **Frontend:** HTML dan CSS
- **Metode:** Sistem Pakar – Forward Chaining
- **Dataset:** Student Performance Factors (Kaggle)

## Refleksi Singkat

Pengembangan aplikasi ini memberikan pemahaman mengenai penerapan sistem pakar dalam bidang pendidikan, khususnya untuk mengidentifikasi faktor-faktor yang berpotensi memengaruhi performa akademik siswa.

Hal yang berhasil dicapai adalah aplikasi dapat menerima data siswa, melakukan pencocokan fakta dengan aturan yang tersedia, menentukan tingkat risiko, serta memberikan rekomendasi.

Keterbatasan sistem terletak pada aturan yang masih ditentukan secara manual dan belum divalidasi secara luas oleh ahli pendidikan. Selain itu, hasil analisis hanya memberikan identifikasi faktor risiko dan bukan merupakan diagnosis resmi maupun prediksi nilai akademik siswa.

Rencana pengembangan selanjutnya adalah menambah basis pengetahuan, melakukan validasi aturan dengan ahli pendidikan, serta meningkatkan tampilan dan fitur aplikasi agar lebih mudah digunakan.