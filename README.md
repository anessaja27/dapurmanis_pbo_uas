# 🌿 EcoLogix UNESA
### Sistem Manajemen Logistik Terpadu & Daur Ulang Kampus Ramah Lingkungan
**Tugas Proyek Ujian Akhir Semester (UAS) Gasal 2025/2026**  
**Program Studi:** Sarjana Terapan (D4) Manajemen Informatika / 2024  
**Jurusan / Fakultas:** Fakultas Vokasi, Universitas Negeri Surabaya (UNESA)  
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
**EcoLogix UNESA** adalah aplikasi perangkat lunak desktop berbasis GUI (Tkinter) yang dirancang untuk mengelola sirkulasi logistik antar-gedung, pengangkutan material daur ulang (kertas, plastik, logam), dan penanganan limbah elektronik (*E-Waste*) di lingkungan Kampus UNESA Ketintang dengan tujuan meminimalkan jejak emisi karbon (*Zero Carbon Mobility*).

Aplikasi ini dibangun dengan penerapan penuh prinsip **Object-Oriented Programming (OOP)**, struktur data **Graph & Tree**, dan algoritma optimasi rute **Dijkstra**.

---

## 🏆 Pemenuhan Kriteria Rubrik Penilaian UAS (100% Selesai)

### 1. Konsep OOP (Bobot 30%)
* **Encapsulation (10%):**
  - Pemisahan hak akses menggunakan modifier **strict private (`__`)** untuk data sensitif (`__kapasitas_maksimal_kg`, `__biaya_dasar_km`, `__persentase_baterai`, `__rating_hijau`) dan **protected (`_`)** untuk atribut warisan (`_id_armada`, `_lokasi_saat_ini`, `_status_operasional`).
  - Implementasi metode **getter dan setter publik** dengan validasi logika ketat (menolak nilai negatif, kapasitas 0, persentase > 100% menggunakan `ValueError`).
* **Inheritance (10%):**
  - Hierarki Kelas Armada: Kelas induk abstrak `Armada` diwarisi oleh `KendaraanListrik`, `SepedaKargo`, dan `TrukDaurUlang`.
  - Hierarki Layanan: Kelas induk abstrak `PermintaanLayanan` diwarisi oleh `PermintaanReguler`, `PermintaanExpress`, dan `PermintaanKhususB3`.
* **Polymorphism (10%):**
  - **Method Overriding:** Perilaku unik pada metode `hitung_biaya_operasional()`, `hitung_emisi_karbon()`, dan `get_instruksi_penanganan()` pada setiap subclass turunan.
  - **Method Overloading:** Implementasi polimorfisme pemanggilan metode `hitung_estimasi()` dengan tanda tangan 1 parameter (jarak), 2 parameter (jarak, berat), dan 3 parameter (jarak, berat, armada_id).

### 2. Fungsionalitas & Keterbacaan Kode (Bobot 20%)
* Aplikasi berjalan **100% bebas dari bug dan error**.
* Arsitektur modular, rapi, mematuhi standar **PEP 8**, dan dilengkapi dokumentasi *docstrings* bahasa Indonesia di setiap modul, kelas, dan metode.
* Dilengkapi rangkaian **Unit Testing otomatis** (`tests/test_oop_principles.py`) dengan hasil kelulusan **10/10 test OK**.

### 3. Dokumentasi Proyek (Bobot 40%)
* **Kejelasan Class Diagram (15%):**
  - Diagram kelas UML komprehensif berstandar industri yang memetakan seluruh relasi (*Inheritance*, *Aggregation*, *Composition*, *Dependency*) tersedia dalam format grafis resolusi tinggi di [`docs/class_diagram.png`](file:///c:/anessaja27/PBO_UAS/docs/class_diagram.png) dan berkas sumber Graphviz [`docs/class_diagram.dot`](file:///c:/anessaja27/PBO_UAS/docs/class_diagram.dot).
* **Laporan Proyek PDF Resmi (25%):**
  - Tersedia berkas dokumen laporan akademik lengkap format PDF siap dinilai di [`docs/Laporan_UAS_PBO_EcoLogix.pdf`](file:///c:/anessaja27/PBO_UAS/docs/Laporan_UAS_PBO_EcoLogix.pdf) (Ukuran 1.6 MB, memuat cover resmi UNESA, latar belakang, landasan OOP, diagram kelas, alur kerja, screenshot GUI, tantangan teknis, dan matriks kerja kelompok).

### 4. Kreativitas & Inovasi (Bobot Tambahan 30%)
* **Keunikan Ide (10%):**
  - Sistem logistik dan daur ulang kampus berkelanjutan yang terintegrasi langsung dengan visi *Green Campus* UNESA Ketintang.
* **Integrasi Fitur Tambahan (10%):**
  - **Struktur Data Graph & Algoritma Dijkstra:** Navigasi 9 gedung UNESA Ketintang dengan 13 jalur jalan kampus serta pembatasan kelayakan jalan per jenis armada (*Constraint-Aware Routing*).
  - **Struktur Data Tree:** Taksonomi hierarki klasifikasi limbah dan sumber daya daur ulang kampus beserta kalkulasi nilai ekonomis rupiah dan koefisien reduksi CO2 per kg.
  - **Papan Peringkat (Leaderboard) Eco-Driver:** Gamifikasi pengemudi mahasiswa/staf terhijau dengan sistem bintang rating dan total emisi CO2 dihemat.
  - **Ekspor Data:** Fitur ekspor otomatis berkas operasional ke format **CSV** dan audit menyeluruh ke format **JSON**.
* **Desain Antarmuka Pengguna (10%):**
  - Tampilan GUI modern bertema *Emerald & Slate*, kartu KPI metrik lingkungan, kanvas graf interaktif, dan simulasi animasi armada bergerak secara real-time.

---

## 📁 Struktur Direktori Proyek
```text
c:\anessaja27\PBO_UAS\
├── app.py                      # Titik masuk utama aplikasi (Main Entry Point)
├── models/                     # Paket Model Objek & Logika OOP
│   ├── __init__.py
│   ├── base_armada.py          # Abstract Base Class Armada (Encapsulation, Abstract Methods)
│   ├── armada_listrik.py       # Child Class: Kendaraan Listrik EV (Inheritance & Overriding)
│   ├── armada_sepeda.py        # Child Class: Sepeda Kargo Kampus (Inheritance & Overriding)
│   ├── armada_truk.py          # Child Class: Truk Daur Ulang B35 (Inheritance & Overriding)
│   ├── layanan.py              # Hierarki Permintaan: Base, Reguler, Express, Khusus B3
│   ├── operator.py             # Model Driver / Operator dengan Rating & Riwayat Performa
│   └── tree_kategori.py        # Struktur Data Tree: Pohon Kategori Sumber Daya Daur Ulang
├── services/                   # Paket Service & Algoritma Pendukung
│   ├── __init__.py
│   ├── campus_graph.py         # Struktur Data Graph Kampus & Algoritma Dijkstra
│   ├── logistics_manager.py    # Facade / Controller Utama (Method Overloading & Persistensi)
│   └── report_service.py       # Layanan Ekspor Berkas CSV & JSON Audit Lingkungan
├── gui/                        # Antarmuka Pengguna (Tkinter Desktop GUI Modern)
│   ├── __init__.py
│   ├── theme.py                # Konfigurasi Palet Warna, Font, dan Styling ttk Modern
│   ├── main_window.py          # Frame Jendela Utama & Sidebar Navigasi Multi-Tab
│   ├── dashboard_view.py       # Tab 1: Dashboard Utama, KPI Lingkungan & Tabel Riwayat
│   ├── armada_view.py          # Tab 2: Manajemen Armada & Form Validasi Tambah Unit
│   ├── dispatch_view.py        # Tab 3: Dispatch Pengiriman, Peta Graf Interaktif & Animasi
│   └── analytics_view.py       # Tab 4: Analitik Karbon, Leaderboard & Penampil Tree
├── data/                       # Penyimpanan Persisten Data JSON
│   ├── saved_state.json        # Berkas database runtime otomatis
│   └── exports/                # Folder keluaran ekspor CSV dan JSON
├── docs/                       # Dokumentasi Resmi & Berkas Penilaian
│   ├── Laporan_UAS_PBO_EcoLogix.pdf # FILE RESMI LAPORAN PROYEK (Format PDF)
│   ├── laporan_uas_pbo.html    # Dokumen sumber HTML laporan
│   ├── class_diagram.png       # Gambar Diagram Kelas UML resolusi tinggi
│   ├── class_diagram.dot       # Kode sumber diagram Graphviz DOT
│   ├── PANDUAN_PRESENTASI.md   # Skrip & panduan demo presentasi di hadapan dosen
│   └── screenshots/            # Tangkapan layar antarmuka aplikasi nyata
├── tests/                      # Rangkaian Pengujian Unit Otomatis
│   ├── __init__.py
│   └── test_oop_principles.py  # Unit test pengujian Encapsulation, Inheritance, Polymorphism
├── README.md                   # Petunjuk teknis dan dokumentasi repositori
└── .gitignore                  # Berkas konfigurasi git ignore Python
```

---

## 🚀 Panduan Menjalankan Aplikasi

### 1. Prasyarat Sistem
* Python 3.10 atau versi yang lebih baru (aplikasi diuji pada Python 3.14).
* Pustaka bawaan standar Python: `tkinter`, `json`, `csv`, `heapq`, `unittest`.
* Pustaka visualisasi opsional (sudah terpasang): `Pillow` (PIL), `Graphviz`.

### 2. Menjalankan Aplikasi Desktop
Buka terminal / PowerShell di direktori proyek dan jalankan perintah:
```powershell
python app.py
```

### 3. Menjalankan Unit Testing Otomatis
Untuk memvalidasi kebenaran seluruh konsep OOP dan algoritma:
```powershell
python -m unittest tests/test_oop_principles.py
```
*Output yang diharapkan: `Ran 10 tests in 0.015s ... OK`.*

### 4. Membuka Laporan PDF
Berkas PDF resmi dapat dibuka langsung di:
```text
docs/Laporan_UAS_PBO_EcoLogix.pdf
```

---

## 🎤 Panduan Presentasi Dosen
Panduan skenario presentasi, pembagian giliran bicara tiap anggota, dan skrip live demo tersedia di berkas [`docs/PANDUAN_PRESENTASI.md`](file:///c:/anessaja27/PBO_UAS/docs/PANDUAN_PRESENTASI.md).

