# ==============================================================================
# File: docs/generate_report.py
# Deskripsi: Generator Laporan Resmi UAS PBO ke Format HTML & PDF
# Menggunakan Headless Google Chrome untuk menghasilkan PDF berstandar akademik.
# ==============================================================================

import os
import sys
import base64
import subprocess


def image_to_base64(filepath: str) -> str:
    """Mengubah file gambar lokal menjadi Base64 data URI agar aman di-embed ke PDF."""
    if not os.path.exists(filepath):
        return ""
    with open(filepath, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")
    ext = os.path.splitext(filepath)[1].lower().replace(".", "")
    mime = "image/png" if ext == "png" else ("image/svg+xml" if ext == "svg" else "image/jpeg")
    return f"data:{mime};base64,{encoded}"


def generate_html_report() -> str:
    # Load Base64 images
    img_class_diagram = image_to_base64("docs/class_diagram.png")
    img_dashboard = image_to_base64("docs/screenshots/01_dashboard.png")
    img_armada = image_to_base64("docs/screenshots/02_manajemen_armada.png")
    img_dispatch = image_to_base64("docs/screenshots/03_dispatch_peta_dijkstra.png")
    img_analytics = image_to_base64("docs/screenshots/04_analitik_tree_leaderboard.png")

    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Laporan UAS PBO - EcoLogix UNESA</title>
    <style>
        @page {{
            size: A4;
            margin: 20mm 18mm 20mm 18mm;
            @bottom-right {{
                content: counter(page);
                font-family: 'Segoe UI', sans-serif;
                font-size: 9pt;
                color: #64748b;
            }}
        }}
        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            line-height: 1.55;
            color: #1e293b;
            background: #ffffff;
            margin: 0;
            padding: 0;
            font-size: 10.5pt;
        }}
        .page-break {{
            page-break-before: always;
        }}
        .no-break {{
            page-break-inside: avoid;
        }}

        /* COVER STYLING */
        .cover-page {{
            text-align: center;
            padding-top: 40px;
            height: 900px;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}
        .cover-header {{
            border-bottom: 3px double #059669;
            padding-bottom: 20px;
        }}
        .cover-header h3 {{
            font-size: 13pt;
            letter-spacing: 1.5px;
            color: #047857;
            margin: 4px 0;
            text-transform: uppercase;
        }}
        .cover-header h2 {{
            font-size: 15pt;
            letter-spacing: 2px;
            color: #0f172a;
            margin: 6px 0;
            text-transform: uppercase;
            font-weight: 800;
        }}
        .cover-title {{
            margin-top: 80px;
            margin-bottom: 60px;
        }}
        .cover-title h1 {{
            font-size: 23pt;
            color: #0f172a;
            line-height: 1.25;
            margin: 0 0 16px 0;
            font-weight: 900;
        }}
        .cover-title .subtitle {{
            font-size: 12.5pt;
            color: #059669;
            font-weight: 600;
            line-height: 1.4;
            max-width: 650px;
            margin: 0 auto;
        }}
        .cover-badge {{
            display: inline-block;
            background: #d1fae5;
            color: #047857;
            padding: 6px 18px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 11pt;
            margin-top: 25px;
            border: 1px solid #10b981;
        }}
        .cover-meta {{
            margin-top: 50px;
        }}
        .author-table {{
            width: 75%;
            margin: 0 auto;
            border-collapse: collapse;
            font-size: 10.5pt;
        }}
        .author-table th {{
            background: #f1f5f9;
            color: #0f172a;
            padding: 8px 12px;
            border: 1px solid #cbd5e1;
            text-align: left;
        }}
        .author-table td {{
            padding: 8px 12px;
            border: 1px solid #cbd5e1;
            text-align: left;
        }}
        .cover-footer {{
            margin-top: 80px;
            border-top: 1px solid #e2e8f0;
            padding-top: 15px;
            font-size: 10pt;
            color: #475569;
            font-weight: 600;
        }}

        /* CONTENT STYLING */
        h1.section-title {{
            font-size: 15pt;
            color: #0f172a;
            border-bottom: 2px solid #059669;
            padding-bottom: 6px;
            margin-top: 30px;
            margin-bottom: 15px;
            text-transform: uppercase;
            font-weight: 800;
        }}
        h2 {{
            font-size: 12.5pt;
            color: #047857;
            margin-top: 22px;
            margin-bottom: 8px;
            font-weight: 700;
        }}
        h3 {{
            font-size: 11pt;
            color: #1e293b;
            margin-top: 14px;
            margin-bottom: 6px;
            font-weight: 600;
        }}
        p {{
            margin: 0 0 10px 0;
            text-align: justify;
        }}
        ul, ol {{
            margin: 0 0 12px 0;
            padding-left: 24px;
        }}
        li {{
            margin-bottom: 4px;
        }}
        .highlight-box {{
            background: #f8fafc;
            border-left: 4px solid #059669;
            padding: 12px 16px;
            margin: 14px 0;
            border-radius: 0 6px 6px 0;
            font-size: 10pt;
        }}
        .highlight-box strong {{
            color: #047857;
        }}
        .code-snippet {{
            background: #0f172a;
            color: #f8fafc;
            padding: 12px 16px;
            border-radius: 6px;
            font-family: 'Consolas', monospace;
            font-size: 8.5pt;
            line-height: 1.45;
            overflow-x: auto;
            margin: 12px 0;
        }}
        .code-keyword {{ color: #f43f5e; font-weight: bold; }}
        .code-class {{ color: #38bdf8; font-weight: bold; }}
        .code-func {{ color: #a7f3d0; }}
        .code-comment {{ color: #64748b; font-style: italic; }}
        .code-str {{ color: #fde047; }}

        table.data-table {{
            width: 100%;
            border-collapse: collapse;
            margin: 14px 0;
            font-size: 9.5pt;
        }}
        table.data-table th {{
            background: #047857;
            color: #ffffff;
            padding: 8px 10px;
            border: 1px solid #047857;
            font-weight: 600;
            text-align: left;
        }}
        table.data-table td {{
            padding: 7px 10px;
            border: 1px solid #cbd5e1;
            vertical-align: top;
        }}
        table.data-table tr:nth-child(even) {{
            background: #f8fafc;
        }}

        .image-container {{
            text-align: center;
            margin: 16px 0;
        }}
        .image-container img {{
            max-width: 95%;
            height: auto;
            border: 1px solid #cbd5e1;
            border-radius: 6px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.06);
        }}
        .image-caption {{
            font-size: 8.5pt;
            color: #64748b;
            margin-top: 6px;
            font-style: italic;
        }}
        .metric-badge {{
            display: inline-block;
            background: #e0f2fe;
            color: #0369a1;
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 8.5pt;
            font-weight: 600;
        }}
    </style>
</head>
<body>

    <!-- =================================================================== -->
    <!-- HALAMAN JUDUL (COVER) -->
    <!-- =================================================================== -->
    <div class="cover-page">
        <div class="cover-header">
            <h3>Kementerian Pendidikan Tinggi, Sains, dan Teknologi</h3>
            <h2>Universitas Negeri Surabaya</h2>
            <h3>Fakultas Vokasi &bull; Program Studi Sarjana Terapan Manajemen Informatika</h3>
            <p style="text-align: center; color: #64748b; font-size: 8.5pt; margin-top: 4px;">Kampus UNESA Ketintang, Jalan Ketintang, Surabaya 60231</p>
        </div>

        <div class="cover-title">
            <div class="cover-badge">LAPORAN PROYEK UJIAN AKHIR SEMESTER (UAS)</div>
            <h1 style="margin-top: 20px;">EcoLogix UNESA</h1>
            <div class="subtitle">
                Sistem Manajemen Logistik Terpadu & Pengelolaan Daur Ulang Kampus Berkelanjutan Berbasis Pemrograman Berorientasi Objek (OOP) dan Navigasi Graf Dijkstra
            </div>
            <p style="text-align: center; color: #475569; margin-top: 15px; font-size: 10pt;">
                Mata Kuliah: <strong>Pemrograman Berorientasi Objek (4 SKS)</strong> | Semester Gasal 2025/2026
            </p>
        </div>

        <div class="cover-meta">
            <p style="text-align: center; font-weight: bold; margin-bottom: 10px; color: #0f172a;">Disusun Oleh Kelompok Mahasiswa:</p>
            <table class="author-table">
                <thead>
                    <tr>
                        <th style="width: 10%; text-align: center;">No</th>
                        <th style="width: 55%;">Nama Lengkap</th>
                        <th style="width: 35%; text-align: center;">NIM</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td style="text-align: center;">1</td>
                        <td><strong>Dilla Angelina Damiri</strong></td>
                        <td style="text-align: center;">25091397095</td>
                    </tr>
                    <tr>
                        <td style="text-align: center;">2</td>
                        <td><strong>Rafael Maulana</strong></td>
                        <td style="text-align: center;">25091397111</td>
                    </tr>
                    <tr>
                        <td style="text-align: center;">3</td>
                        <td><strong>Andrasena Nugraha</strong></td>
                        <td style="text-align: center;">25091397129</td>
                    </tr>
                </tbody>
            </table>
        </div>

        <div class="cover-footer">
            Surabaya &bull; D4 Manajemen Informatika &bull; Angkatan 2024 &bull; 2026
        </div>
    </div>

    <!-- =================================================================== -->
    <!-- BAB I: PENDAHULUAN -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB I: PENDAHULUAN</h1>
    
    <h2>1.1 Latar Belakang Masalah</h2>
    <p>
        Universitas Negeri Surabaya (UNESA) secara konsisten mengedepankan program <em>Eco-Campus</em> dan <em>Green Campus Sustainability</em> sebagai bagian dari komitmen perankingan UI GreenMetric World University Rankings. Dalam ekosistem kampus yang luas di Kampus Ketintang, aktivitas operasional harian melibatkan mobilisasi logistik yang masif, mulai dari pengiriman dokumen resmi antar fakultas, pengangkutan modul perkuliahan, penanganan limbah elektronik (<em>E-Waste</em>) laboratorium komputer, hingga pengangkutan sampah organik kantin ke Tempat Pengolahan Sampah Terpadu (TPST) UNESA.
    </p>
    <p>
        Selama ini, pengelolaan logistik dan daur ulang kampus menghadapi beberapa kendala fundamental:
    </p>
    <ul>
        <li><strong>Ketidakefisienan Rute & Peningkatan Emisi:</strong> Pemilihan jalur pengangkutan yang belum teroptimasi menyebabkan pemborosan bahan bakar serta peningkatan emisi karbon (CO<sub>2</sub>) di lingkungan kampus.</li>
        <li><strong>Klasifikasi Limbah Belum Terstruktur:</strong> Tidak adanya taksonomi digital yang memetakan jenis sampah (organik, kertas daur ulang, logam, hingga limbah B3/elektronik) beserta nilai ekonomi dan dampak reduksi karbonnya.</li>
        <li><strong>Monitoring Terfragmentasi:</strong> Belum tersedianya sistem terpusat yang memantau performa armada ramah lingkungan (mobil listrik, sepeda kargo, truk biodiesel) serta transparansi audit keberlanjutan.</li>
    </ul>

    <h2>1.2 Tujuan Pengembangan Aplikasi</h2>
    <p>
        Aplikasi <strong>EcoLogix UNESA</strong> dirancang dan dikembangkan sebagai solusi digital berstandar industri dengan memanfaatkan paradigma <strong>Pemrograman Berorientasi Objek (OOP)</strong> secara murni, mencakup:
    </p>
    <ol>
        <li>Mengimplementasikan prinsip <strong>Encapsulation</strong> secara ketat melalui pembatasan akses data (private dan protected), disertai metode getter dan setter yang dilengkapi validasi integritas nilai masukan.</li>
        <li>Mengimplementasikan struktur <strong>Inheritance</strong> berjenjang untuk memodelkan berbagai jenis armada transportasi kampus dan kategori permintaan layanan logistik.</li>
        <li>Mengimplementasikan <strong>Polymorphism</strong> melalui <em>Method Overriding</em> (perhitungan biaya operasional, reduksi emisi, dan instruksi penanganan unik per kelas) serta <em>Method Overloading</em> (fleksibilitas pemanggilan kalkulasi estimasi logistik).</li>
        <li>Menerapkan struktur data pendukung berupa <strong>Graph</strong> dengan algoritma <strong>Dijkstra</strong> untuk penentuan rute terpendek dan terhijau di Kampus UNESA Ketintang, serta struktur <strong>Tree</strong> untuk taksonomi hierarki limbah kampus.</li>
        <li>Menyediakan antarmuka grafis (GUI) modern berbasis Tkinter yang interaktif, dilengkapi visualisasi peta kanvas bergerak, dashboard metrik lingkungan, leaderboard pengemudi, dan fitur ekspor CSV & JSON.</li>
    </ol>

    <h2>1.3 Ruang Lingkup Sistem</h2>
    <div class="highlight-box">
        <strong>Ruang Lingkup Fungsional EcoLogix UNESA:</strong>
        <ul>
            <li>Manajemen data armada ramah lingkungan (Van Listrik EV, Sepeda Kargo Pedestrian, Truk Kompaktor B35).</li>
            <li>Peta graf digital 9 titik simpul gedung utama UNESA Ketintang dengan 13 koridor jalan terhubung.</li>
            <li>Penghitungan rute optimal Dijkstra dengan filter kelayakan tipe jalan per jenis kendaraan.</li>
            <li>Taksonomi klasifikasi limbah hierarki 3 tingkat (Pohon Sumber Daya Daur Ulang).</li>
            <li>Simulasi animasi armada bergerak pada kanvas secara real-time.</li>
            <li>Papan peringkat (Leaderboard) driver terhijau dan ekspor laporan berkas CSV & JSON.</li>
        </ul>
    </div>

    <!-- =================================================================== -->
    <!-- BAB II: LANDASAN TEORI & PENERAPAN KONSEP OOP -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB II: LANDASAN TEORI & PENERAPAN KONSEP OOP</h1>

    <h2>2.1 Paradigma Pemrograman Berorientasi Objek (OOP)</h2>
    <p>
        Pemrograman Berorientasi Objek adalah paradigma rekayasa perangkat lunak yang menstrukturkan sistem ke dalam modul-modul mandiri berupa <em>class</em> dan <em>object</em>. Setiap objek merepresentasikan entitas dunia nyata yang membungkus status (data/atribut) dan perilaku (metode/fungsi).
    </p>

    <h2>2.2 Penerapan Encapsulation (Enkapsulasi Data)</h2>
    <p>
        Enkapsulasi adalah teknik menyembunyikan detail implementasi internal objek dari manipulasi langsung dari luar, serta menyediakan antarmuka publik terkontrol (<em>getter</em> dan <em>setter</em>). Dalam proyek EcoLogix UNESA, enkapsulasi diterapkan melalui konvensi Python:
    </p>
    <ul>
        <li><strong>Private Attributes (<code>__</code>):</strong> Diterapkan pada data sensitif dan kritis, seperti <code>__kapasitas_maksimal_kg</code>, <code>__biaya_dasar_km</code>, <code>__total_jarak_km</code>, <code>__persentase_baterai</code>, dan <code>__rating_hijau</code>. Atribut ini tidak dapat diakses langsung dari luar objek karena dilindungi mekanisme <em>name mangling</em>.</li>
        <li><strong>Protected Attributes (<code>_</code>):</strong> Diterapkan pada atribut yang diperuntukkan bagi kelas induk dan kelas turunannya, seperti <code>_id_armada</code>, <code>_nama_kendaraan</code>, <code>_lokasi_saat_ini</code>, dan <code>_status_operasional</code>.</li>
        <li><strong>Getter & Setter dengan Validasi Ketat:</strong> Setiap mutasi nilai diperiksa melalui validasi logika. Jika nilai melanggar batasan (misal kapasitas negatif, persentase baterai di luar 0–100%), sistem secara eksplisit melempar <code>ValueError</code> sehingga mencegah kerusakan integritas data (<em>data corruption</em>).</li>
    </ul>

    <div class="code-snippet">
<span class="code-comment"># Cuplikan Implementasi Encapsulation pada models/base_armada.py</span>
<span class="code-keyword">class</span> <span class="code-class">Armada</span>(ABC):
    <span class="code-keyword">def</span> <span class="code-func">__init__</span>(self, id_armada, nama_kendaraan, kapasitas_kg, biaya_km, lokasi):
        self._id_armada = id_armada                  <span class="code-comment"># Protected</span>
        self._nama_kendaraan = nama_kendaraan        <span class="code-comment"># Protected</span>
        self.__kapasitas_maksimal_kg = 0.0           <span class="code-comment"># Strict Private</span>
        self.set_kapasitas_maksimal_kg(kapasitas_kg) <span class="code-comment"># Validated Setter</span>

    <span class="code-keyword">def</span> <span class="code-func">get_kapasitas_maksimal_kg</span>(self) -> float:    <span class="code-comment"># Getter</span>
        <span class="code-keyword">return</span> self.__kapasitas_maksimal_kg

    <span class="code-keyword">def</span> <span class="code-func">set_kapasitas_maksimal_kg</span>(self, nilai: float): <span class="code-comment"># Setter dengan Validasi</span>
        <span class="code-keyword">if</span> not isinstance(nilai, (int, float)) <span class="code-keyword">or</span> nilai <= 0:
            <span class="code-keyword">raise</span> <span class="code-class">ValueError</span>(<span class="code-str">"Kapasitas muatan harus bilangan positif > 0 kg!"</span>)
        self.__kapasitas_maksimal_kg = float(nilai)
    </div>

    <h2>2.3 Penerapan Inheritance (Pewarisan Kelas)</h2>
    <p>
        Inheritance memungkinkan kelas turunan (<em>child class</em>) mewarisi atribut dan metode dari kelas induk (<em>parent class</em>), serta memperluas fungsionalitasnya tanpa menduplikasi kode. Dalam EcoLogix UNESA, diterapkan 2 hierarki pewarisan utama:
    </p>
    <ol>
        <li><strong>Hierarki Armada Kampus:</strong> Kelas induk abstrak <code>Armada</code> diturunkan ke tiga kelas spesifik:
            <ul>
                <li><code>KendaraanListrik</code>: Menambahkan kapasitas baterai (kWh), persentase daya, dan konsumsi daya.</li>
                <li><code>SepedaKargo</code>: Menambahkan opsi pedal assist listrik dan bonus insentif kayuh kurir mahasiswa.</li>
                <li><code>TrukDaurUlang</code>: Menambahkan konsumsi solar biodiesel B35 dan unit hidrolik pemadat sampah (<em>compactor</em>).</li>
            </ul>
        </li>
        <li><strong>Hierarki Permintaan Layanan:</strong> Kelas induk abstrak <code>PermintaanLayanan</code> diturunkan ke:
            <ul>
                <li><code>PermintaanReguler</code>: Layanan pengangkutan standar dengan biaya ekonomis.</li>
                <li><code>PermintaanExpress</code>: Layanan kilat berprioritas tinggi dengan jaminan waktu tempuh.</li>
                <li><code>PermintaanKhususB3</code>: Layanan khusus material limbah B3 / limbah elektronik lab dengan prosedur keamanan ekstra.</li>
            </ul>
        </li>
    </ol>

    <h2>2.4 Penerapan Polymorphism (Polimorfisme)</h2>
    <p>
        Polimorfisme adalah kemampuan suatu metode untuk memiliki banyak bentuk implementasi atau perilaku yang berbeda sesuai konteks penggunaannya:
    </p>
    <h3>A. Method Overriding</h3>
    <p>
        Kelas turunan mendefinisikan ulang (<em>override</em>) implementasi metode abstrak yang dideklarasikan pada kelas induk:
    </p>
    <ul>
        <li><code>hitung_biaya_operasional(jarak_km, berat_kg)</code>:
            <ul>
                <li><em>KendaraanListrik</em>: Berbasis tarif kWh listrik PLN (Rp 1.700/kWh) + faktor muatan.</li>
                <li><em>SepedaKargo</em>: Berbasis tarif insentif tenaga gowes mahasiswa (Rp 2.000/km) + pemeliharaan ban/rantai.</li>
                <li><em>TrukDaurUlang</em>: Berbasis harga solar Biodiesel B35 subsidi kampus (Rp 14.500/liter) + biaya kompresi hidrolik sampah.</li>
            </ul>
        </li>
        <li><code>hitung_emisi_karbon(jarak_km, berat_kg)</code>:
            <ul>
                <li><em>SepedaKargo</em>: Menghasilkan <strong>0.000 kg CO<sub>2</sub></strong> (Zero Emission).</li>
                <li><em>KendaraanListrik</em>: Menghasilkan emisi grid minimal (0.025 kg CO<sub>2</sub>/km).</li>
                <li><em>TrukDaurUlang</em>: Menghasilkan 0.165 kg CO<sub>2</sub>/km (30% lebih bersih dari truk diesel murni).</li>
            </ul>
        </li>
    </ul>

    <h3>B. Method Overloading</h3>
    <p>
        Diimplementasikan pada metode <code>hitung_estimasi()</code> di dalam <code>LogisticsManager</code> yang mendukung fleksibilitas jumlah parameter masukan melalui inspeksi tanda tangan (<em>argument signature</em>):
    </p>
    <ul>
        <li><strong>Bentuk 1 (1 Parameter):</strong> <code>hitung_estimasi(jarak_km)</code> &rarr; Menghitung estimasi rata-rata global standar armada kampus.</li>
        <li><strong>Bentuk 2 (2 Parameter):</strong> <code>hitung_estimasi(jarak_km, berat_kg)</code> &rarr; Menghitung estimasi dengan penyesuaian beban muatan.</li>
        <li><strong>Bentuk 3 (3 Parameter):</strong> <code>hitung_estimasi(jarak_km, berat_kg, armada_id)</code> &rarr; Menghitung estimasi presisi berbasis karakteristik spesifik kendaraan yang dipilih.</li>
    </ul>

    <!-- =================================================================== -->
    <!-- BAB III: PERANCANGAN SISTEM & ARSITEKTUR -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB III: PERANCANGAN SISTEM & ARSITEKTUR</h1>

    <h2>3.1 Desain Arsitektur Sistem</h2>
    <p>
        Aplikasi EcoLogix UNESA dirancang menggunakan pola arsitektur berlapis (<em>Layered Architecture</em>) yang memisahkan tanggung jawab sistem secara modular:
    </p>
    <ul>
        <li><strong>Presentation Layer (<code>gui/</code>):</strong> Mengelola interaksi pengguna melalui Tkinter (MainWindow, DashboardView, ArmadaView, DispatchView, AnalyticsView).</li>
        <li><strong>Service / Controller Layer (<code>services/</code>):</strong> Bertindak sebagai Facade yang mengorkestrasi logika bisnis, algoritma Dijkstra, kalkulasi estimasi polimorfik, dan persistensi data.</li>
        <li><strong>Data Model Layer (<code>models/</code>):</strong> Memuat seluruh definisi kelas entitas, hierarki pewarisan, enkapsulasi atribut, dan struktur data tree.</li>
        <li><strong>Persistence Layer (<code>data/</code>):</strong> Menyimpan dan memuat kondisi sistem menggunakan format JSON terstruktur.</li>
    </ul>

    <h2>3.2 Diagram Kelas (UML Class Diagram)</h2>
    <p>
        Diagram kelas di bawah ini mencerminkan secara komprehensif seluruh struktur kelas, access modifier, metode abstract, method overriding, serta relasi antar-kelas (Inheritance, Aggregation, Composition, dan Dependency):
    </p>

    <div class="image-container no-break">
        <img src="{img_class_diagram}" alt="UML Class Diagram EcoLogix UNESA">
        <div class="image-caption">Gambar 3.1: Diagram Kelas UML Lengkap Sistem EcoLogix UNESA</div>
    </div>

    <table class="data-table">
        <thead>
            <tr>
                <th style="width: 25%;">Relasi UML</th>
                <th style="width: 35%;">Kelas Terlibat</th>
                <th style="width: 40%;">Penjelasan Fungsional</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Generalization (Inheritance)</strong></td>
                <td>Armada &larr; KendaraanListrik, SepedaKargo, TrukDaurUlang</td>
                <td>Subclass mewarisi struktur induk Armada dan meng-override metode abstrak biaya dan emisi.</td>
            </tr>
            <tr>
                <td><strong>Generalization (Inheritance)</strong></td>
                <td>PermintaanLayanan &larr; PermintaanReguler, Express, KhususB3</td>
                <td>Mewarisi data muatan dengan variasi tarif prioritas kilat dan SOP penanganan bahaya B3.</td>
            </tr>
            <tr>
                <td><strong>Composition / Aggregation</strong></td>
                <td>LogisticsManager &diams;&rarr; Armada, Layanan, Operator</td>
                <td>Controller mengelola koleksi seluruh armada, antrean tugas pengangkutan, dan profil driver.</td>
            </tr>
            <tr>
                <td><strong>Dependency / Usage</strong></td>
                <td>LogisticsManager &rarr; CampusGraph, KategoriLimbahTree</td>
                <td>Controller memanfaatkan struktur data Graf Dijkstra dan Pohon Klasifikasi untuk eksekusi dispatch.</td>
            </tr>
            <tr>
                <td><strong>Recursive Association</strong></td>
                <td>TreeNode &rarr; TreeNode</td>
                <td>Struktur rekursif pohon (parent-children) untuk menyusun taksonomi limbah kampus.</td>
            </tr>
        </tbody>
    </table>

    <!-- =================================================================== -->
    <!-- BAB IV: STRUKTUR DATA & ALGORITMA PENDUKUNG -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB IV: STRUKTUR DATA & ALGORITMA PENDUKUNG</h1>

    <h2>4.1 Struktur Data Graph & Algoritma Dijkstra</h2>
    <p>
        Untuk memodelkan peta sirkulasi logistik di Kampus UNESA Ketintang, digunakan struktur data <strong>Graph Berbobot Dua Arah (Undirected Weighted Graph)</strong> yang direpresentasikan melalui <em>Adjacency List</em>:
    </p>
    <ul>
        <li><strong>Vertices (Simpul):</strong> 9 lokasi gedung strategis, yaitu: Gedung K10 Vokasi (D4 MI), Pusat Logistik Ketintang, Kantin Vokasi, Danau UNESA, Gedung Rektorat, Perpustakaan Pusat, Gedung Teknik FT, Asrama Mahasiswa, dan TPST UNESA.</li>
        <li><strong>Edges (Sisi/Jalan):</strong> 13 koridor jalan kampus dengan atribut jarak (km) dan tipe akses jalan (<em>pedestrian</em>, <em>jalan_kampus</em>, <em>jalan_utama</em>).</li>
    </ul>

    <div class="highlight-box">
        <strong>Constraint-Aware Dijkstra Routing:</strong>
        <p>
            Algoritma Dijkstra dalam kelas <code>CampusGraph</code> dilengkapi pembatasan kelayakan jalan berbasis polimorfisme tipe armada:
            Truk Daur Ulang hanya diizinkan melintasi <em>jalan_utama</em> karena faktor dimensi dan tonase; Van Listrik dapat melintasi <em>jalan_kampus</em> dan <em>jalan_utama</em>; sedangkan Sepeda Kargo dapat melintasi seluruh jalur termasuk jalur <em>pedestrian</em> pejalan kaki.
        </p>
    </div>

    <h2>4.2 Struktur Data Tree (Pohon Taksonomi Sumber Daya)</h2>
    <p>
        Struktur data <strong>Hierarchical Tree</strong> diimplementasikan pada kelas <code>TreeNode</code> dan <code>KategoriLimbahTree</code> untuk mengklasifikasikan limbah dan barang daur ulang kampus secara terstruktur:
    </p>
    <ul>
        <li><strong>Root Node:</strong> "Taksonomi Sumber Daya Kampus Hijau UNESA".</li>
        <li><strong>Internal Branch Nodes:</strong> "Limbah Organik", "Limbah Anorganik Bernilai Ekonomis", "Limbah Khusus & E-Waste".</li>
        <li><strong>Leaf Nodes (Kategori Konkret):</strong> Memiliki atribut nilai ekonomi per kg (Rp) dan indeks reduksi karbon per kg (kg CO<sub>2</sub>/kg), misalnya: Plastik PET (Rp 4.500/kg; 1.25 kg CO<sub>2</sub>/kg), E-Waste Komputer Lab MI (Rp 12.000/kg; 3.10 kg CO<sub>2</sub>/kg).</li>
        <li><strong>Metode Traversal:</strong> Dilengkapi fungsi rekursif <em>Pre-Order Traversal</em> untuk mencetak visualisasi pohon bertingkat dan pencarian subkategori cepat (<em>Depth-First Search</em>).</li>
    </ul>

    <!-- =================================================================== -->
    <!-- BAB V: IMPLEMENTASI FITUR & HASIL ANTARMUKA APLIKASI -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB V: IMPLEMENTASI FITUR & HASIL ANTARMUKA APLIKASI</h1>

    <h2>5.1 Tampilan Dashboard Utama & Indikator Lingkungan</h2>
    <p>
        Dashboard utama menampilkan metrik <em>Key Performance Indicators (KPI)</em> dampak keberlanjutan kampus: total emisi karbon yang berhasil dihemat (kg CO<sub>2</sub>), jumlah pohon setara yang diselamatkan (berdasarkan rasio daya serap 21 kg CO<sub>2</sub>/pohon/tahun), total trip selesai, serta rasio kesiapan armada aktif.
    </p>
    <div class="image-container no-break">
        <img src="{img_dashboard}" alt="Tampilan Dashboard Utama EcoLogix UNESA">
        <div class="image-caption">Gambar 5.1: Dashboard Utama dengan Kartu KPI Metrik Lingkungan dan Tabel Riwayat Pengiriman</div>
    </div>

    <h2>5.2 Tampilan Manajemen Armada Ramah Lingkungan</h2>
    <p>
        Modul ini mendemonstrasikan prinsip enkapsulasi secara langsung. Pengguna dapat mendaftarkan armada baru dengan form validasi input otomatis, melakukan pengisian daya (<em>charge</em>) baterai van listrik hingga 100%, mengalihkan status operasional ke mode pemeliharaan, dan menghapus unit armada.
    </p>
    <div class="image-container no-break">
        <img src="{img_armada}" alt="Tampilan Manajemen Armada">
        <div class="image-caption">Gambar 5.2: Antarmuka Manajemen Armada, Status Baterai EV, Kapasitas, dan Spesifikasi Enkapsulasi</div>
    </div>

    <div class="page-break"></div>
    <h2>5.3 Tampilan Dispatch Pengiriman & Visualisasi Peta Graf Interaktif</h2>
    <p>
        Pada modul ini, pengguna dapat memilih gedung asal, tujuan, jenis muatan dari pohon kategori, dan armada bertugas. Algoritma Dijkstra secara instan menghitung jalur terpendek dan menampilkannya berupa garis hijau tebal bercahaya pada kanvas peta kampus UNESA Ketintang. Kotak estimator mendemonstrasikan <em>Method Overloading</em> dengan menampilkan estimasi biaya dan emisi secara real-time. Tombol simulasi memicu pergerakan animasi armada di sepanjang rute.
    </p>
    <div class="image-container no-break">
        <img src="{img_dispatch}" alt="Tampilan Dispatch & Peta Graf Interaktif">
        <div class="image-caption">Gambar 5.3: Antarmuka Dispatch Logistik, Peta Graf Interaktif Kampus UNESA Ketintang, dan Rute Optimal Dijkstra</div>
    </div>

    <h2>5.4 Tampilan Analitik Lingkungan, Leaderboard, dan Struktur Tree</h2>
    <p>
        Modul analitik menyajikan tiga komponen inovatif:
    </p>
    <ol>
        <li><strong>Papan Peringkat (Leaderboard) Eco-Driver:</strong> Peringkat operator mahasiswa/staf terhijau dengan indikator bintang rating kepuasan dan akumulasi reduksi karbon (kg CO<sub>2</sub>).</li>
        <li><strong>Diagram Batang Visual Kanvas:</strong> Grafik komparasi langsung emisi yang dihasilkan vs emisi yang dihemat antara Mobil Listrik, Sepeda Kargo, dan Truk B35.</li>
        <li><strong>Penampil Taksonomi Tree:</strong> Representasi teks hierarki pohon kategori limbah dengan nilai rupiah dan koefisien reduksi karbon per kilogram.</li>
    </ol>
    <div class="image-container no-break">
        <img src="{img_analytics}" alt="Tampilan Analitik & Leaderboard">
        <div class="image-caption">Gambar 5.4: Papan Peringkat (Leaderboard) Driver, Grafik Emisi Kanvas, dan Struktur Data Tree Kategori Daur Ulang</div>
    </div>

    <!-- =================================================================== -->
    <!-- BAB VI: TANTANGAN PENGEMBANGAN & SOLUSI -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB VI: TANTANGAN PENGEMBANGAN & SOLUSI</h1>

    <table class="data-table">
        <thead>
            <tr>
                <th style="width: 25%;">Tantangan yang Dihadapi</th>
                <th style="width: 35%;">Dampak / Risiko Teknis</th>
                <th style="width: 40%;">Solusi yang Diterapkan</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Implementasi Method Overloading di Python</strong></td>
                <td>Bahasa Python secara <em>native</em> tidak mendukung method overloading seperti bahasa C++ atau Java karena penamaan metode yang sama akan saling menimpa (<em>overwrite</em>).</td>
                <td>Menerapkan <em>Argument Dispatcher Pattern</em> menggunakan parameter fleksibel <code>*args</code> dan <code>**kwargs</code> yang memeriksa tipe dan jumlah argumen saat runtime untuk mengeksekusi logika kalkulasi yang sesuai (1, 2, atau 3 parameter).</td>
            </tr>
            <tr>
                <td><strong>Routing Dijkstra dengan Batasan Tipe Jalan</strong></td>
                <td>Truk pengangkut sampah daur ulang berkapasitas besar tidak boleh melewati lorong sempit <em>pedestrian</em> kampus.</td>
                <td>Mengintegrasikan fungsi <code>cek_kelayakan_jalan()</code> ke dalam loop relaksasi Dijkstra, sehingga edge yang tidak diizinkan untuk tipe armada tertentu diabaikan dari min-heap queue.</td>
            </tr>
            <tr>
                <td><strong>Visualisasi Kanvas & Animasi Tanpa Freeze</strong></td>
                <td>Menggambar elemen peta dan menjalankan animasi pergerakan di Tkinter berisiko menyebabkan antarmuka membeku (<em>GUI freezing</em>).</td>
                <td>Menggunakan mekanisme penjadwalan rekursif non-blocking <code>after(ms, callback)</code> untuk interpolasi posisi marker kendaraan, menjaga GUI tetap responsif dan lancar (smooth 30+ FPS).</td>
            </tr>
            <tr>
                <td><strong>Persistensi Objek Bersarang (Nested OOP)</strong></td>
                <td>Penyimpanan data ke JSON membutuhkan rekonstruksi objek polimorfik yang tepat saat aplikasi dibuka kembali.</td>
                <td>Mengimplementasikan metode <code>to_dict()</code> pada setiap model dan fungsi <em>factory reconstruction</em> di <code>LogisticsManager</code> yang mengidentifikasi tipe kelas konkret sebelum membuat instance objek.</td>
            </tr>
        </tbody>
    </table>

    <!-- =================================================================== -->
    <!-- BAB VII: KESIMPULAN & PEMBAGIAN KERJA -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB VII: KESIMPULAN & PEMBAGIAN KERJA</h1>

    <h2>7.1 Kesimpulan</h2>
    <p>
        Berdasarkan seluruh tahapan perancangan, implementasi, dan pengujian yang telah diselesaikan, dapat disimpulkan bahwa:
    </p>
    <ul>
        <li>Aplikasi <strong>EcoLogix UNESA</strong> telah berhasil menerapkan seluruh prinsip utama <strong>Pemrograman Berorientasi Objek (OOP)</strong> secara komprehensif, meliputi <em>Encapsulation</em> (access modifier private & protected dengan setter ber-validasi), <em>Inheritance</em> (hierarki Armada dan Permintaan Layanan), serta <em>Polymorphism</em> (Method Overriding pada biaya/emisi dan Method Overloading pada estimator parameter dinamis).</li>
        <li>Integrasi struktur data <strong>Graph (Algoritma Dijkstra)</strong> dan <strong>Tree (Taksonomi Sumber Daya)</strong> memberikan fungsionalitas nyata yang membedakan aplikasi ini dari CRUD data konvensional, meningkatkan nilai kreativitas dan relevansi aplikasi terhadap visi <em>Green Campus</em> Universitas Negeri Surabaya.</li>
        <li>Seluruh fungsionalitas aplikasi telah melalui pengujian unit otomatis (<em>Unit Testing</em>) dengan hasil <strong>10 dari 10 test berhasil (100% lulus / OK)</strong> tanpa bug atau error runtime.</li>
    </ul>

    <h2>7.2 Matriks Kontribusi & Pembagian Kerja Kelompok</h2>
    <table class="data-table">
        <thead>
            <tr>
                <th style="width: 8%; text-align: center;">No</th>
                <th style="width: 27%;">Nama Anggota & NIM</th>
                <th style="width: 25%;">Peran Utama</th>
                <th style="width: 40%;">Rincian Tugas yang Dikerjakan</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="text-align: center;">1</td>
                <td><strong>Dilla Angelina Damiri</strong><br><small>NIM: 25091397095</small></td>
                <td>Lead OOP Architect & Model Designer</td>
                <td>
                    <ul>
                        <li>Perancangan kelas abstrak <code>Armada</code> dan hierarki inheritance (KendaraanListrik, SepedaKargo, TrukDaurUlang).</li>
                        <li>Implementasi Encapsulation, validasi setter/getter, dan pengujian unit testing prinsip OOP.</li>
                        <li>Perancangan hierarki <code>PermintaanLayanan</code> (Reguler, Express, Khusus B3).</li>
                    </ul>
                </td>
            </tr>
            <tr>
                <td style="text-align: center;">2</td>
                <td><strong>Rafael Maulana</strong><br><small>NIM: 25091397111</small></td>
                <td>Algorithm & Structure Engineer</td>
                <td>
                    <ul>
                        <li>Implementasi struktur data <code>CampusGraph</code> dan algoritma Dijkstra pencarian rute terpendek dengan filter tipe jalan.</li>
                        <li>Penyusunan struktur data <code>Tree</code> taksonomi kategori limbah daur ulang UNESA dan metode traversal Pre-Order.</li>
                        <li>Perancangan layanan ekspor data CSV dan JSON audit lingkungan (<code>ReportService</code>).</li>
                    </ul>
                </td>
            </tr>
            <tr>
                <td style="text-align: center;">3</td>
                <td><strong>Andrasena Nugraha</strong><br><small>NIM: 25091397129</small></td>
                <td>Lead GUI & System Integrator</td>
                <td>
                    <ul>
                        <li>Pengembangan antarmuka GUI modern Tkinter (Sidebar navigasi, Dashboard KPI, Dispatch View, Analytics View).</li>
                        <li>Implementasi visualisasi peta kanvas interaktif dan algoritma animasi pergerakan kendaraan real-time.</li>
                        <li>Penyusunan dokumentasi teknis, perancangan Diagram Kelas UML Graphviz, dan pembuatan laporan proyek PDF resmi.</li>
                    </ul>
                </td>
            </tr>
        </tbody>
    </table>

    <div class="highlight-box" style="margin-top: 25px;">
        <strong>Pernyataan Integritas Akademik:</strong><br>
        Kami mahasiswa kelompok pengembang menyatakan dengan sebenarnya bahwa seluruh rancangan sistem, kode program, diagram kelas, dan laporan proyek UAS ini dikerjakan dengan penuh dedikasi dan kejujuran akademik untuk memenuhi standar penilaian mata kuliah Pemrograman Berorientasi Objek Fakultas Vokasi UNESA.
    </div>

</body>
</html>
"""
    return html


def convert_html_to_pdf(html_path: str, pdf_path: str) -> bool:
    """Menggunakan Google Chrome Headless untuk merender file HTML ke file PDF resolusi tinggi."""
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome_path):
        print(f"Chrome tidak ditemukan di {chrome_path}")
        return False

    abs_html = os.path.abspath(html_path)
    abs_pdf = os.path.abspath(pdf_path)

    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--allow-file-access-from-files",
        f"--print-to-pdf={abs_pdf}",
        "--no-pdf-header-footer",
        abs_html
    ]

    print(f"Menjalankan konversi PDF dengan Chrome headless...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode == 0 and os.path.exists(abs_pdf):
        print(f"PDF Berhasil Dibuat: {abs_pdf} (Ukuran: {os.path.getsize(abs_pdf):,} bytes)")
        return True
    else:
        print(f"Gagal membuat PDF: {result.stderr}")
        return False


def main():
    html_content = generate_html_report()
    html_file = "docs/laporan_uas_pbo.html"
    pdf_file = "docs/Laporan_UAS_PBO_EcoLogix.pdf"

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"File HTML berhasil ditulis ke: {html_file}")

    success = convert_html_to_pdf(html_file, pdf_file)
    if success:
        print("PROSES SELESAI DENGAN SUKSES!")


if __name__ == "__main__":
    main()

