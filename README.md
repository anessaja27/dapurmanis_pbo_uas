# 🥐 Dapur Manis Enterprise (OOP Edition)
### Sistem Manajemen Bakery, Point of Sale (POS), & Navigasi Kurir Terpadu
**Tugas Proyek Ujian Akhir Semester (UAS) Gasal 2025/2026**  
**Program Studi:** Sarjana Terapan (D4) Manajemen Informatika / 2024  
**Fakultas Vokasi &bull; Universitas Negeri Surabaya (UNESA)**  
**Mata Kuliah:** Pemrograman Berorientasi Objek (4 SKS)  

---

## 👥 Identitas Anggota Kelompok Pengembang
| No | Nama Lengkap | NIM | Peran Utama |
|:--:|:---|:---:|:---|
| 1 | **Dilla Angelina Damiri** | 25091397095 | Lead OOP Architect & Model Designer |
| 2 | **Rafael Maulana** | 25091397111 | Algorithm & Structure Engineer |
| 3 | **Andrasena Nugraha** | 25091397129 | Lead GUI & System Integrator |

---

## 🎯 Gambaran Umum Proyek
**Dapur Manis Enterprise** adalah aplikasi desktop berbasis GUI (Tkinter) yang dirancang dengan paradigma **Pemrograman Berorientasi Objek (OOP)** murni untuk mengelola operasional toko kue & patisserie **Dapur Manis**. Aplikasi ini terintegrasi langsung dengan data riil dari database [`db_dapurmanis.sql`](DapurManis_OOP/data/db_dapurmanis.sql) (20 produk utama, 60 SKU varian porsi *Slice/Half/Whole*, 8 add-on kue, 6 voucher promo, dan 55 transaksi pesanan).

> 📁 **Lokasi Source Code Utama:** [`DapurManis_OOP/`](DapurManis_OOP/)

---

## 🏆 Pemenuhan Rubrik Penilaian UAS PBO

### 1. Konsep OOP (Bobot 30%)
* **Encapsulation (10%):**
  - Modifier **strict private (`__`)** untuk data sensitif (`__hpp`, `__stok`, `__margin_keuntungan_persen`, `__varian_porsi`, `__harga_addon`, `__kuota`).
  - Modifier **protected (`_`)** untuk atribut warisan (`_id_produk`, `_nama_produk`, `_kategori`, `_status_proses`).
  - Metode *getter* & *setter* publik dengan validasi ketat (melempar `ValueError` jika input negatif atau stok tidak mencukupi).
* **Inheritance (10%):**
  - **Hierarki Produk:** Kelas induk abstrak `ProdukBakery` &rarr; `CakeTart`, `PastryCroissant`, `DonatGourmet`, dan `CookiesMacaron`.
  - **Hierarki Pesanan:** Kelas induk abstrak `Pesanan` &rarr; `PesananDineInTakeaway`, `PesananDelivery`, dan `PesananCustomCatering`.
* **Polymorphism (10%):**
  - **Method Overriding:** `hitung_harga_jual()`, `hitung_lama_simpan_hari()` (Cake 3 hari, Pastry 2 hari, Donat 1 hari, Cookies 14 hari), dan `get_biaya_layanan_tambahan()`.
  - **Method Overloading:** `hitung_kalkulasi_pesanan()` pada `BakeryManager` mendukung 1 parameter (subtotal), 2 parameter (subtotal, voucher), dan 3 parameter (subtotal, voucher, jarak delivery km).

### 2. Struktur Data & Algoritma Pendukung
* **Graph & Algoritma Dijkstra + Haversine:** Navigasi rute kurir toko di 9 titik lokasi Surabaya, dilengkapi formula ongkir otomatis sesuai `fn_hitung_ongkir` (ongkir dasar Rp 5.000 untuk jarak &le; 2 km, + Rp 2.500/km tambahan).
* **Struktur Data Tree:** Taksonomi hierarki bahan baku & resep bakery (`ResepBahanTree`) dengan *Pre-Order Traversal*.

### 3. Fitur Kasir & Dashboard Terbaru
* **60 SKU Varian Porsi (`Slice`, `Half`, `Whole`)** dengan harga modal, harga jual, dan stok masing-masing.
* **Multi Add-on Kue & Tulisan Kue** (Lilin Standard Gratis, Lilin Spiral, Topper HBD, Kartu Ucapan, Box Hampers, dll).
* **Role-Based Access Control (RBAC):** Pengalihan peran akun database (`admin_dapur`, `kasir_dapur`, `baker_dapur`).
* **Ekspor Laporan:** Ekspor riwayat penjualan ke **CSV** dan audit lengkap ke **JSON**.

### 4. Dokumentasi & Pengujian (Bobot 40%)
* **UML Class Diagram:** [`DapurManis_OOP/docs/class_diagram.png`](DapurManis_OOP/docs/class_diagram.png)
* **Laporan Proyek PDF Resmi:** [`DapurManis_OOP/docs/Laporan_UAS_PBO_DapurManis.pdf`](DapurManis_OOP/docs/Laporan_UAS_PBO_DapurManis.pdf)
* **Slide Presentasi 16:9 PDF:** [`DapurManis_OOP/docs/Slide_Presentasi_DapurManis.pdf`](DapurManis_OOP/docs/Slide_Presentasi_DapurManis.pdf)
* **Unit Testing Otomatis:** 10/10 Unit Tests lulus (`OK`) di [`DapurManis_OOP/tests/test_dapurmanis_oop.py`](DapurManis_OOP/tests/test_dapurmanis_oop.py).

---

## 🚀 Cara Menjalankan Aplikasi

### 1. Menjalankan Aplikasi Kasir & Dashboard (GUI)
Klik dua kali [`DapurManis_OOP/run.bat`](DapurManis_OOP/run.bat) atau jalankan melalui terminal:
```powershell
cd DapurManis_OOP
python app.py
```

### 2. Menjalankan Unit Testing OOP
Klik dua kali [`DapurManis_OOP/test.bat`](DapurManis_OOP/test.bat) atau jalankan:
```powershell
cd DapurManis_OOP
python -m unittest tests/test_dapurmanis_oop.py
```
