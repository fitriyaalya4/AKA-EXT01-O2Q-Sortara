# AKA-EXT01-O2Q-Sortara

Nama anggota kelompok :
1. Lia Maulida As Sa'adah   (103012680045)
2. Fitriya Nur Alyashifa    (103012680046)

Deskripsi :

Implementasikan Merge Sort versi iteratif (bottom-up) dan rekursif (top-down) untuk mengurutkan data destinasi wisata dan kunjungan berdasarkan rating atau jumlah kunjungan destinasi.
# Sortara

Website lokal analisis Merge Sort untuk dataset Indonesia Tourism Destination. Tampilan mengadaptasi proyek WISORT-Go: CSS dan foto asli dipertahankan.

## Menjalankan

1. Instal Python 3.10 atau lebih baru.
2. Buka terminal pada folder yang berisi `app.py`.
3. Jalankan `python -m pip install -r requirements.txt`.
4. Jalankan `python app.py`, lalu buka http://127.0.0.1:5000.

Jika Windows menggunakan launcher `py`, ganti `python` dengan `py`. Tidak membutuhkan Laragon, database, atau JavaScript.

## Lima halaman

Beranda (dataset dan pencarian), Algoritma (pilih metode), Konfigurasi (n, kolom, arah), Hasil, Analisis. Form konfigurasi mengirim POST ke /hasil. Hasil pengujian terakhir disimpan dalam variabel pengujian di memori server, tanpa session. Hasil dan Analisis membaca pengujian yang sama; sebelum pengujian keduanya menampilkan pesan belum ada data. Data pengujian hilang saat server dihentikan atau dimulai ulang. Ini rancangan localhost untuk satu pengguna, bukan penyimpanan terpisah untuk banyak pengguna. Kedua metode selalu diukur pada input identik; pilihan metode menentukan hasil yang ditampilkan. Tabel dapat digulir tanpa pagination atau ekspor CSV.

## File Python

- `app.py`: route Flask, validasi input dan pengukuran untuk grafik.
- `dataset.py`: membaca dua CSV menggunakan modul csv.
- `merge_sort.py`: implementasi manual top-down dan bottom-up serta rata-rata 20 pengulangan dengan perf_counter, 3 pemanasan, urutan eksekusi bergantian, dan penghitungan perbandingan terpisah. sorted() hanya digunakan sebagai referensi verifikasi, di luar pengukuran.
- `test_merge_sort.py`: uji kesesuaian hasil (python -m unittest).

Dataset: https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination
Jumlah penilaian adalah jumlah baris rating pengguna per destinasi, bukan kunjungan aktual. Rating berasal dari kolom Rating pada data destinasi.

## Analisis AKA

Halaman Analisis menampilkan grafik running time dan tabel jumlah perbandingan aktual. Operasi dasar adalah perbandingan nilai pada fungsi merge. Pembahasan kompleksitas dan kesimpulan pengujian disusun dalam laporan tugas besar.
