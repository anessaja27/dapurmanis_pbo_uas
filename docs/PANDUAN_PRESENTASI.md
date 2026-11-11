# 🎤 PANDUAN & SKRIP PRESENTASI DEMO PROYEK UAS PBO
## EcoLogix UNESA - Smart Green Campus Logistics & Waste Management System
**Program Studi:** Sarjana Terapan (D4) Manajemen Informatika / 2024  
**Fakultas Vokasi - Universitas Negeri Surabaya (UNESA)**  
**Mata Kuliah:** Pemrograman Berorientasi Objek (4 SKS) &bull; Semester Gasal 2025/2026  

---

### 👥 Anggota Kelompok & Pembagian Peran Presentasi:
1. **Dilla Angelina Damiri (NIM: 25091397095)** &rarr; *Pembuka, Latar Belakang & Konsep OOP (Encapsulation & Inheritance)*
2. **Rafael Maulana (NIM: 25091397111)** &rarr; *Konsep Polymorphism (Overriding & Overloading) & Struktur Data (Graph Dijkstra & Tree)*
3. **Andrasena Nugraha (NIM: 25091397129)** &rarr; *Live Demo Aplikasi, Fitur Tambahan (Export & Leaderboard), Tantangan & Penutup*

---

## ⏱️ Rencana Alokasi Waktu (Total: 10 - 15 Menit)

| Bagian | Durasi | Pembicara | Fokus Utama |
|---|---|---|---|
| **Bagian 1: Pembuka & Latar Belakang** | 2 Menit | Dilla Angelina Damiri | Visi Green Campus UNESA, masalah logistik kampus, solusi EcoLogix |
| **Bagian 2: Arsitektur & Desain OOP** | 3 Menit | Dilla Angelina Damiri | Diagram Kelas UML, Encapsulation, Hierarki Inheritance |
| **Bagian 3: Polimorfisme & Struktur Data** | 3 Menit | Rafael Maulana | Method Overriding & Overloading, Graph Dijkstra, Tree Kategori |
| **Bagian 4: Live Demo Aplikasi** | 5 Menit | Andrasena Nugraha | Menjalankan aplikasi, simulasi rute Dijkstra, canvas animation, ekspor |
| **Bagian 5: Kesimpulan & Tanya Jawab** | 2 Menit | Bersama | Refleksi tantangan pengembangan, Q&A dosen penguji |

---

## 📑 Skrip Presentasi Slide demi Slide

### Bagian 1: Pembukaan & Latar Belakang (Dilla Angelina Damiri)
> *"Selamat pagi/siang kepada Bapak/Ibu Dosen Penguji mata kuliah Pemrograman Berorientasi Objek. Kami dari kelompok D4 Manajemen Informatika angkatan 2024, beranggotakan saya sendiri Dilla Angelina Damiri, rekan saya Rafael Maulana, dan Andrasena Nugraha.*
> 
> *Hari ini kami mempersembahkan proyek UAS kami yang berjudul **EcoLogix UNESA: Sistem Manajemen Logistik Terpadu & Daur Ulang Kampus Ramah Lingkungan**.*
> 
> *Latar belakang proyek ini berangkat dari komitmen nyata UNESA sebagai Green Campus peringkat atas di UI GreenMetric. Setiap harinya, ada ratusan pergerakan logistik di kampus Ketintang: berkas perkuliahan, modul ujian, sisa makanan kantin, hingga limbah elektronik Lab Komputer D4 Manajemen Informatika. Selama ini rutenya belum teroptimasi sehingga menimbulkan pemborosan emisi karbon.*
> 
> *EcoLogix hadir memecahkan masalah ini dengan menerapkan paradigma OOP murni dan algoritma optimasi rute cerdas."*

---

### Bagian 2: Arsitektur & Desain OOP (Dilla Angelina Damiri)
> *(Tampilkan Gambar `docs/class_diagram.png`)*
> 
> *"Mari kita tinjau desain arsitektur aplikasi pada Diagram Kelas UML kami:*
> 1. ***Encapsulation (10%):***
>    - *Kami menerapkan access modifier secara ketat. Atribut sensitif seperti `__kapasitas_maksimal_kg`, `__biaya_dasar_km`, dan `__persentase_baterai` bersifat **strict private** (`__`), sedangkan atribut turunan seperti `_id_armada` bersifat **protected** (`_`).*
>    - *Kami membuat metode getter dan setter yang dilengkapi validasi data (misalnya: menolak nilai kapasitas negatif atau baterai di luar 0–100% dengan Exception handling `ValueError`).*
> 
> 2. ***Inheritance (10%):***
>    - *Kami memiliki kelas induk abstrak `Armada` yang diturunkan ke 3 kelas konkret: `KendaraanListrik` (Van EV), `SepedaKargo` (bebas polusi pedestrian), dan `TrukDaurUlang` (pemadat sampah berbahan bakar Biodiesel B35).*
>    - *Selain itu, kelas `PermintaanLayanan` diwariskan ke `PermintaanReguler`, `PermintaanExpress`, dan `PermintaanKhususB3`.*
> 
> *Selanjutnya konsep Polimorfisme dan Algoritma akan dijelaskan oleh rekan saya, Rafael."*

---

### Bagian 3: Polimorfisme & Struktur Data (Rafael Maulana)
> *"Terima kasih Dilla. Saya akan menjelaskan pilar OOP ketiga dan struktur data pendukung:*
> 
> 1. ***Polymorphism (10%):***
>    - ***Method Overriding:*** *Setiap subclass meng-override metode `hitung_biaya_operasional()` dan `hitung_emisi_karbon()`. Contohnya, Sepeda Kargo memiliki emisi 0.000 kg CO2 (Zero Emission), Van Listrik berbasis kWh grid, sedangkan Truk menggunakan formula emisi solar Biodiesel B35.*
>    - ***Method Overloading:*** *Pada metode `hitung_estimasi()`, sistem kami mendukung 3 bentuk pemanggilan:*
>      - *Bentuk 1 parameter: hanya jarak (estimasi standar kampus).*
>      - *Bentuk 2 parameter: jarak dan berat muatan.*
>      - *Bentuk 3 parameter: jarak, berat muatan, dan spesifik ID armada terpilih.*
> 
> 2. ***Struktur Data & Algoritma Pendukung:***
>    - ***Graph & Algoritma Dijkstra:*** *Kami memodelkan 9 gedung utama UNESA Ketintang dan 13 ruas jalan ke dalam Adjacency List. Algoritma Dijkstra mencari jalur terpendek dan terhijau dengan filter akses jalan (misalnya Truk dilarang lewat jalur pejalan kaki).*
>    - ***Tree Data Structure:*** *Kami membangun `KategoriLimbahTree` dengan Pre-Order Traversal untuk memetakan taksonomi limbah Organik, Anorganik, hingga E-Waste elektronik Lab MI beserta nilai ekonomi per kg-nya.*
> 
> *Sekarang, mari kita saksikan demo langsung aplikasi yang akan dipandu oleh Andrasena."*

---

### Bagian 4: Live Demo Aplikasi (Andrasena Nugraha)
*(Jalankan `python app.py` di terminal, aplikasi GUI terbuka)*

> *"Terima kasih Rafael. Sekarang mari kita lihat langsung antarmuka aplikasi EcoLogix UNESA:*
> 
> 1. ***Dashboard Utama:***
>    - *(Tunjukkan 4 Kartu KPI):* *Di sini kita bisa melihat total emisi karbon yang berhasil kita hemat (kg CO2), jumlah pohon setara yang diselamatkan, total trip sukses, dan kesiapan armada.*
> 
> 2. ***Manajemen Armada (Encapsulation Demo):***
>    - *(Klik Tab 'Manajemen Armada'):* *Terlihat tabel data armada dengan spesifikasi enkapsulasinya.*
>    - *(Klik 'Daftarkan Armada Baru'):* *Coba masukkan nilai negatif misal kapasitas `-50` &rarr; Muncul validasi 'Kapasitas muatan harus bernilai positif > 0 kg!'. Ini membuktikan enkapsulasi setter bekerja sempurna.*
>    - *(Klik 'Isi Daya Baterai EV'):* *Baterai mobil listrik langsung terisi penuh 100%.*
> 
> 3. ***Dispatch & Peta Graf Interaktif (Dijkstra Demo):***
>    - *(Klik Tab 'Dispatch & Peta Graf'):* *Di sebelah kanan terdapat kanvas interaktif peta Kampus UNESA Ketintang dengan simpul-simpul gedung ikonik.*
>    - *Pilih asal: `Gedung K10 Vokasi (D4 MI)`, tujuan: `TPST & Bank Sampah Terpadu`.*
>    - *Lihat kotak 'Estimasi Cerdas': Saat kita mengubah pilihan armada dan muatan, kalkulasi method overloading langsung menghitung estimasi biaya dan emisi.*
>    - *(Klik 'Jalankan Dispatch Sekarang'):* *Sistem mengeksekusi algoritma Dijkstra, menghitung penghematan CO2, memperbarui reputasi driver, dan:*
>    - *(Klik 'Simulasikan Pergerakan Armada'):* *Marker armada bergerak mulus di sepanjang rute optimal dari gedung Vokasi ke TPST UNESA!*
> 
> 4. ***Analitik Lingkungan & Leaderboard:***
>    - *(Klik Tab 'Analitik & Leaderboard'):* *Terdapat Papan Peringkat (Leaderboard) driver mahasiswa terhijau, diagram batang kanvas perbandingan emisi, dan penampil hierarki Tree kategori daur ulang.*
> 
> 5. ***Fitur Ekspor:***
>    - *(Klik 'Ekspor CSV' dan 'Ekspor JSON'):* *Seluruh berkas operasional dan audit langsung tergenerate otomatis di folder `data/exports/`.*
> 
> *Selain itu, kami juga telah menyertakan **Laporan Resmi UAS format PDF** berukuran 1.6 MB di dalam repositori proyek (`docs/Laporan_UAS_PBO_EcoLogix.pdf`) yang siap dinilai oleh dosen."*

---

### Bagian 5: Penutup (Bersama)
> *"Demikian presentasi dari kelompok kami. EcoLogix UNESA membuktikan bahwa penerapan konsep OOP, Algoritma Graf, dan Struktur Data Tree dapat menghasilkan solusi nyata yang berdaya guna bagi kampus hijau kita. Terima kasih atas perhatian Bapak/Ibu dosen, kami siap menerima pertanyaan atau masukan."*

---

## 🛠️ Checklist Persiapan Sebelum Demo:
- [x] Pastikan Python 3 terinstal dan dependensi bawaan aktif.
- [x] Jalankan unit test sebelum demo: `python -m unittest tests/test_oop_principles.py` (Pastikan output: `Ran 10 tests ... OK`).
- [x] Siapkan file PDF laporan di folder: `docs/Laporan_UAS_PBO_EcoLogix.pdf`.
- [x] Jalankan aplikasi dengan perintah: `python app.py`.

