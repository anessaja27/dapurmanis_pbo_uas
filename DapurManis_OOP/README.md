# 🥐 Dapur Manis Enterprise (OOP Edition)
### Sistem Manajemen Bakery, Point of Sale (POS), dan Navigasi Kurir Terpadu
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
**Dapur Manis Enterprise** adalah evolusi sistem bakery & patisserie yang dibangun dengan arsitektur **Pemrograman Berorientasi Objek (OOP)** murni, dilengkapi sistem Kasir POS, Pipeline Antrean Dapur (*Kitchen Display System*), Navigasi Kurir Pengiriman berbasis **Algoritma Dijkstra (Graph)**, serta Manajemen Formula Bahan Baku berbasis **Struktur Data Tree**.

---

## 🏆 Pemenuhan Rubrik Penilaian UAS (100% Lengkap)

### 1. Konsep OOP (Bobot 30%)
* **Encapsulation (10%):**
  - Modifier **strict private (`__`)** untuk `__hpp`, `__stok`, `__margin_keuntungan_persen`, `__total_terjual`.
  - Metode *getter* dan *setter* publik dengan **validasi logika ketat** yang melempar `ValueError` jika data bernilai negatif.
* **Inheritance (10%):**
  - Hierarki Produk: `ProdukBakery` (Induk) &rarr; `CakeTart`, `PastryCroissant`, `DonatGourmet` (Anak).
  - Hierarki Pesanan: `Pesanan` (Induk) &rarr; `PesananDineInTakeaway`, `PesananDelivery`, `PesananCustomCatering`.
* **Polymorphism (10%):**
  - **Method Overriding:** Metode `hitung_harga_jual()` dan masa simpan `hitung_lama_simpan_hari()` diimplementasikan secara spesifik pada masing-masing kategori produk.
  - **Method Overloading:** Metode `hitung_kalkulasi_pesanan()` mendukung 3 variasi pemanggilan: 1 parameter (subtotal), 2 parameter (subtotal & voucher), dan 3 parameter (subtotal, voucher, & jarak delivery km).

### 2. Struktur Data & Algoritma Pendukung
* **Graph & Algoritma Dijkstra:** Navigasi 9 titik pengantaran di Surabaya (Ketintang, UNESA, Royal Plaza, Bungkul, Wonokromo, Lidah Wetan, Rungkut, Gubeng) dengan kalkulasi jarak terpendek dan tarif ongkos kirim otomatis.
* **Struktur Data Tree:** Taksonomi hierarki bahan baku bakery dengan traversal *Pre-Order* dan rincian harga per gram.

### 3. Fungsionalitas & Dokumentasi (Bobot 40%)
* **UML Class Diagram:** [`docs/class_diagram.png`](file:///c:/anessaja27/PBO_UAS/DapurManis_OOP/docs/class_diagram.png).
* **Laporan Proyek PDF Resmi:** [`docs/Laporan_UAS_PBO_DapurManis.pdf`](file:///c:/anessaja27/PBO_UAS/DapurManis_OOP/docs/Laporan_UAS_PBO_DapurManis.pdf) (1.04 MB).
* **Pengujian Unit Otomatis:** 9/9 Unit Tests lolos (100% OK) di `tests/test_dapurmanis_oop.py`.

---

## 🚀 Panduan Menjalankan Program

### 1. Menjalankan Aplikasi Desktop
Klik dua kali berkas `run.bat` atau jalankan via terminal:
```powershell
python app.py
```

### 2. Menjalankan Pengujian Unit Otomatis
Klik dua kali berkas `test.bat` atau jalankan:
```powershell
python -m unittest tests/test_dapurmanis_oop.py
```
*(Output: `Ran 9 tests in 0.009s ... OK`)*

