1. Penjelasan Program
Program ini merupakan program sederhana berbasis bahasa pemrograman Python yang dibuat menggunakan konsep Object Oriented Programming (OOP) dan modular. Program dibagi menjadi beberapa bagian utama agar struktur kode lebih rapi, mudah dipahami, dan mudah dikembangkan.
Tujuan Program
Tujuan dari program ini adalah:
Menerima input data dari pengguna
Mengolah data sesuai kebutuhan
Menampilkan hasil pengolahan data kepada pengguna dalam bentuk yang mudah dibaca

Menerapkan validasi input untuk menghindari kesalahan saat program dijalankan

Struktur Program
Program dibagi menjadi tiga class utama, yaitu:

Class Data

Berfungsi sebagai tempat penyimpanan data

Menggunakan atribut (variabel dalam class) untuk menyimpan input dari pengguna

Tidak melakukan proses perhitungan atau tampilan

Class Process

Berfungsi untuk mengolah data yang berasal dari class Data

Berisi logika program seperti perhitungan, pengolahan, atau validasi tambahan

Mengambil data dari object Data dan menghasilkan output yang sudah diproses

Class View

Berfungsi untuk menampilkan hasil kepada pengguna

Menampilkan output dalam bentuk teks atau tabel sederhana

Tidak mengolah data, hanya menampilkan hasil dari class Process

Alur Kerja Program
Program dijalankan

Pengguna diminta untuk memasukkan data

Data divalidasi menggunakan pengecekan dan exception

Data disimpan ke dalam class Data

Data diproses oleh class Process

Hasil akhir ditampilkan oleh class View

Program selesai

2. Penjelasan Pembuatan Program
1. Analisis Kebutuhan
Langkah pertama adalah memahami ketentuan tugas UAS, yaitu:

Program harus menggunakan OOP

Program harus modular

Program harus memiliki input, proses, dan output

Program harus memiliki validasi input

Dari analisis tersebut, diputuskan untuk membagi program menjadi tiga class utama: Data, Process, dan View.

2. Perancangan Class
Setelah analisis, dilakukan perancangan struktur class:

Menentukan atribut apa saja yang dibutuhkan pada class Data

Menentukan metode (function) yang akan digunakan untuk memproses data

Menentukan cara menampilkan hasil ke pengguna

Perancangan ini bertujuan agar setiap class memiliki tanggung jawab yang jelas.

3. Implementasi Program
Tahap implementasi dilakukan dengan langkah berikut:

Membuat class Data untuk menyimpan input pengguna

Membuat class Process untuk mengolah data

Membuat class View untuk menampilkan hasil

Menghubungkan ketiga class tersebut pada bagian program utama

4. Validasi dan Exception Handling
Validasi input diterapkan menggunakan:

Pengecekan tipe data

Penggunaan try-except untuk menangani kesalahan input

Hal ini bertujuan agar program tidak berhenti secara tiba-tiba ketika pengguna memasukkan data yang salah.

5. Pengujian Program
Program diuji dengan beberapa kondisi:

Input benar

Input salah (huruf saat diminta angka)

Input kosong

Dari pengujian tersebut, program dapat berjalan sesuai dengan yang diharapkan.

6. Penyempurnaan
Setelah pengujian, dilakukan perapihan kode:

Penamaan variabel diperjelas

Struktur kode dirapikan

Komentar ditambahkan agar kode mudah dipahami
