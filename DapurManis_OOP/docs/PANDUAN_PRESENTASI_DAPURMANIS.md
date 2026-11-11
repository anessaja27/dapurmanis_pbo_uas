# 🎤 PANDUAN & SKRIP PRESENTASI DEMO PROYEK UAS PBO
## Dapur Manis Enterprise - Bakery Management & Smart POS System
**Program Studi:** Sarjana Terapan (D4) Manajemen Informatika / 2024  
**Fakultas Vokasi - Universitas Negeri Surabaya (UNESA)**  
**Mata Kuliah:** Pemrograman Berorientasi Objek (4 SKS) &bull; Semester Gasal 2025/2026  

---

### 👥 Anggota Kelompok & Pembagian Peran:
1. **Dilla Angelina Damiri (NIM: 25091397095)** &rarr; *Pembukaan, Latar Belakang & Prinsip OOP (Encapsulation & Inheritance)*
2. **Rafael Maulana (NIM: 25091397111)** &rarr; *Prinsip Polymorphism (Overriding & Overloading) & Struktur Data (Graph Dijkstra & Tree Resep)*
3. **Andrasena Nugraha (NIM: 25091397129)** &rarr; *Live Demo Aplikasi (Kasir POS, Antrean Dapur, Peta Kurir), Ekspor & Penutup*

---

## 📑 Skrip Pembagian Bicara:

### 1. Pembukaan & Konsep OOP (Dilla Angelina Damiri)
> *"Selamat pagi/siang kepada Bapak/Ibu Dosen Penguji. Kami dari kelompok D4 Manajemen Informatika angkatan 2024, beranggotakan Dilla Angelina Damiri, Rafael Maulana, dan Andrasena Nugraha.*
> 
> *Proyek UAS PBO yang kami kembangkan berjudul **Dapur Manis Enterprise**, sebuah sistem informasi bakery dan POS terpadu yang memadukan arsitektur OOP murni dengan navigasi kurir graf.*
> 
> *Pada Diagram Kelas UML kami:*
> - ***Encapsulation (10%):*** *Atribut kritis seperti `__hpp`, `__stok`, dan `__margin_keuntungan_persen` bersifat strict private (`__`). Pengubahan nilai diatur melalui setter publik dengan validasi ketat yang melempar exception `ValueError` apabila input bernilai negatif.*
> - ***Inheritance (10%):*** *Kelas induk abstrak `ProdukBakery` diturunkan ke kelas spesifik `CakeTart`, `PastryCroissant`, dan `DonatGourmet`. Selain itu kelas `Pesanan` diturunkan ke `PesananDineInTakeaway`, `PesananDelivery`, dan `PesananCustomCatering`."*

### 2. Polimorfisme & Struktur Data (Rafael Maulana)
> *"Melanjutkan dari Dilla, pilar polimorfisme dan algoritma diimplementasikan melalui:*
> - ***Polymorphism Overriding:*** *Setiap kategori kue meng-override metode `hitung_harga_jual()` dan masa simpan `hitung_lama_simpan_hari()` sesuai karakteristik bahan baku (Cake 3 hari chiller, Pastry 2 hari, Donat 1 hari).*
> - ***Polymorphism Overloading:*** *Metode `hitung_kalkulasi_pesanan()` mendukung 3 signature berbeda: 1 parameter (subtotal), 2 parameter (subtotal & voucher), dan 3 parameter (subtotal, voucher, & jarak pengiriman delivery).*
> - ***Graph & Algoritma Dijkstra:*** *Memodelkan 9 titik antar di Surabaya dengan jarak km, di mana rute terpendek dan tarif ongkos kirim dihitung otomatis oleh algoritma Dijkstra.*
> - ***Tree Data Structure:*** *Mengklasifikasikan bahan baku bakery (Tepung, Dairy, Topping) menggunakan Pre-Order Traversal lengkap dengan cost per gram."*

### 3. Live Demo Aplikasi (Andrasena Nugraha)
> *(Jalankan `python app.py`)*
> 
> *"Sekarang mari kita lihat langsung antarmukanya:*
> 1. ***Tab Kasir POS:*** *Katalog menu menampilkan Biscoff Cheesecake, Croissant Prancis, dan Donat Boston. Kita bisa memilih kue, memasukkan jumlah, memilih voucher promo pintar (misal `MANISBARU` diskon 15%), dan memproses transaksi.*
> 2. ***Tab Antrean Dapur:*** *Pesanan masuk ke status 'Sedang Dipanggang', kemudian staf baker dapat memperbarui status menjadi 'Siap Kirim' hingga 'Selesai'.*
> 3. ***Tab Rute Kurir (Dijkstra):*** *Peta graf Surabaya menampilkan titik toko di Ketintang ke alamat pembeli. Jalur terpendek menyala tebal, dan tombol simulasi menggerakkan motor kurir secara real-time.*
> 4. ***Tab Stok & Tree:*** *Menampilkan pengelolaan stok fisik dan pohon taksonomi resep.*
> 5. ***Tab Keuangan & Ekspor:*** *Grafik penjualan dan tombol satu-klik ekspor ke format CSV dan JSON."*

