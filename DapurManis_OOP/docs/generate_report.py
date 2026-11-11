# ==============================================================================
# File: docs/generate_report.py
# Deskripsi: Generator Laporan Resmi UAS PBO Dapur Manis ke Format HTML & PDF.
# ==============================================================================

import os
import sys
import base64
import subprocess


def image_to_base64(filepath: str) -> str:
    if not os.path.exists(filepath):
        return ""
    with open(filepath, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("utf-8")
    ext = os.path.splitext(filepath)[1].lower().replace(".", "")
    mime = "image/png" if ext == "png" else "image/jpeg"
    return f"data:{mime};base64,{encoded}"


def generate_html_report() -> str:
    img_class_diagram = image_to_base64("docs/class_diagram.png")
    img_pos = image_to_base64("docs/screenshots/01_kasir_pos.png")
    img_pesanan = image_to_base64("docs/screenshots/02_antrean_dapur.png")
    img_delivery = image_to_base64("docs/screenshots/03_rute_kurir_dijkstra.png")
    img_inventory = image_to_base64("docs/screenshots/04_stok_resep_tree.png")
    img_finance = image_to_base64("docs/screenshots/05_keuangan_ekspor.png")

    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Laporan UAS PBO - Dapur Manis Enterprise</title>
    <style>
        @page {{
            size: A4;
            margin: 20mm 18mm 20mm 18mm;
            @bottom-right {{
                content: counter(page);
                font-family: 'Segoe UI', sans-serif;
                font-size: 9pt;
                color: #7c6a62;
            }}
        }}
        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            line-height: 1.55;
            color: #2b1810;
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
            border-bottom: 3px double #800020;
            padding-bottom: 20px;
        }}
        .cover-header h3 {{
            font-size: 13pt;
            letter-spacing: 1.5px;
            color: #800020;
            margin: 4px 0;
            text-transform: uppercase;
        }}
        .cover-header h2 {{
            font-size: 15pt;
            letter-spacing: 2px;
            color: #2b1810;
            margin: 6px 0;
            text-transform: uppercase;
            font-weight: 800;
        }}
        .cover-title {{
            margin-top: 80px;
            margin-bottom: 60px;
        }}
        .cover-title h1 {{
            font-size: 24pt;
            color: #800020;
            line-height: 1.25;
            margin: 0 0 16px 0;
            font-weight: 900;
        }}
        .cover-title .subtitle {{
            font-size: 12.5pt;
            color: #78350f;
            font-weight: 600;
            line-height: 1.4;
            max-width: 650px;
            margin: 0 auto;
        }}
        .cover-badge {{
            display: inline-block;
            background: #fbeae8;
            color: #800020;
            padding: 6px 18px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 11pt;
            margin-top: 25px;
            border: 1px solid #800020;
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
            background: #faf4ed;
            color: #2b1810;
            padding: 8px 12px;
            border: 1px solid #ebdcd0;
            text-align: left;
        }}
        .author-table td {{
            padding: 8px 12px;
            border: 1px solid #ebdcd0;
            text-align: left;
        }}
        .cover-footer {{
            margin-top: 80px;
            border-top: 1px solid #ebdcd0;
            padding-top: 15px;
            font-size: 10pt;
            color: #7c6a62;
            font-weight: 600;
        }}

        h1.section-title {{
            font-size: 15pt;
            color: #800020;
            border-bottom: 2px solid #800020;
            padding-bottom: 6px;
            margin-top: 30px;
            margin-bottom: 15px;
            text-transform: uppercase;
            font-weight: 800;
        }}
        h2 {{
            font-size: 12.5pt;
            color: #800020;
            margin-top: 22px;
            margin-bottom: 8px;
            font-weight: 700;
        }}
        h3 {{
            font-size: 11pt;
            color: #2b1810;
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
            background: #faf4ed;
            border-left: 4px solid #800020;
            padding: 12px 16px;
            margin: 14px 0;
            border-radius: 0 6px 6px 0;
            font-size: 10pt;
        }}
        .highlight-box strong {{
            color: #800020;
        }}
        .code-snippet {{
            background: #2a1518;
            color: #fff8f0;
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
        .code-func {{ color: #fde047; }}
        .code-comment {{ color: #a88e84; font-style: italic; }}

        table.data-table {{
            width: 100%;
            border-collapse: collapse;
            margin: 14px 0;
            font-size: 9.5pt;
        }}
        table.data-table th {{
            background: #800020;
            color: #ffffff;
            padding: 8px 10px;
            border: 1px solid #800020;
            font-weight: 600;
            text-align: left;
        }}
        table.data-table td {{
            padding: 7px 10px;
            border: 1px solid #ebdcd0;
            vertical-align: top;
        }}
        table.data-table tr:nth-child(even) {{
            background: #faf4ed;
        }}

        .image-container {{
            text-align: center;
            margin: 16px 0;
        }}
        .image-container img {{
            max-width: 95%;
            height: auto;
            border: 1px solid #ebdcd0;
            border-radius: 6px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.06);
        }}
        .image-caption {{
            font-size: 8.5pt;
            color: #7c6a62;
            margin-top: 6px;
            font-style: italic;
        }}
    </style>
</head>
<body>

    <!-- =================================================================== -->
    <!-- COVER PAGE -->
    <!-- =================================================================== -->
    <div class="cover-page">
        <div class="cover-header">
            <h3>Kementerian Pendidikan Tinggi, Sains, dan Teknologi</h3>
            <h2>Universitas Negeri Surabaya</h2>
            <h3>Fakultas Vokasi &bull; Program Studi Sarjana Terapan Manajemen Informatika</h3>
            <p style="text-align: center; color: #7c6a62; font-size: 8.5pt; margin-top: 4px;">Kampus UNESA Ketintang, Jalan Ketintang, Surabaya 60231</p>
        </div>

        <div class="cover-title">
            <div class="cover-badge">LAPORAN PROYEK UJIAN AKHIR SEMESTER (UAS)</div>
            <h1 style="margin-top: 20px;">Dapur Manis Enterprise</h1>
            <div class="subtitle">
                Sistem Manajemen Toko Roti & Point of Sale (POS) Terpadu Berbasis Object-Oriented Programming (OOP), Navigasi Kurir Dijkstra, dan Taksonomi Resep Bahan
            </div>
            <p style="text-align: center; color: #7c6a62; margin-top: 15px; font-size: 10pt;">
                Mata Kuliah: <strong>Pemrograman Berorientasi Objek (4 SKS)</strong> | Semester Gasal 2025/2026
            </p>
        </div>

        <div class="cover-meta">
            <p style="text-align: center; font-weight: bold; margin-bottom: 10px; color: #2b1810;">Disusun Oleh Kelompok Mahasiswa:</p>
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
        Industri kuliner bakery dan patisserie modern menuntut efisiensi operasional yang tinggi, mulai dari pengelolaan stok bahan baku yang sensitif terhadap kedaluwarsa, pengaturan harga jual berbasis Harga Pokok Produksi (HPP) yang fluktuatif, pipeline antrean pesanan dapur (baking queue), hingga ketepatan pengantaran pesanan delivery ke tangan konsumen.
    </p>
    <p>
        <strong>Dapur Manis</strong> hadir sebagai sistem informasi manajemen bakery enterprise yang dirancang khusus mengintegrasikan seluruh lini bisnis toko roti secara terpusat, dengan menerapkan arsitektur <strong>Pemrograman Berorientasi Objek (OOP)</strong> murni yang kokoh, modular, dan teruji.
    </p>

    <h2>1.2 Tujuan Proyek</h2>
    <ol>
        <li>Menerapkan prinsip <strong>Encapsulation</strong> untuk mengamankan data rahasia formula resep, HPP, margin keuntungan, dan stok dengan validasi ketat.</li>
        <li>Membangun struktur <strong>Inheritance</strong> bertingkat pada kategori produk kue (CakeTart, PastryCroissant, DonatGourmet) dan tipe pesanan (DineIn/Takeaway, Delivery, Custom Catering).</li>
        <li>Mengimplementasikan <strong>Polymorphism</strong> melalui <em>Method Overriding</em> (kalkulasi harga jual, masa kedaluwarsa, biaya layanan) dan <em>Method Overloading</em> (kalkulasi pesanan multi-parameter).</li>
        <li>Mengintegrasikan struktur data <strong>Graph (Algoritma Dijkstra)</strong> untuk rute kurir pengiriman kue di Surabaya, serta <strong>Tree</strong> untuk taksonomi bahan baku resep dengan traversal Pre-Order.</li>
        <li>Menyediakan antarmuka grafis desktop GUI modern (Tkinter) bertema estetika Burgundy & Warm Cream yang intuitif dan profesional.</li>
    </ol>

    <!-- =================================================================== -->
    <!-- BAB II: LANDASAN TEORI & PENERAPAN KONSEP OOP -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB II: LANDASAN TEORI & PENERAPAN KONSEP OOP</h1>

    <h2>2.1 Encapsulation (Enkapsulasi Data)</h2>
    <p>
        Enkapsulasi diterapkan untuk melindungi integritas atribut objek:
    </p>
    <ul>
        <li><strong>Strict Private (<code>__</code>):</strong> Diterapkan pada <code>__hpp</code>, <code>__margin_keuntungan_persen</code>, <code>__stok</code>, dan <code>__total_terjual</code>.</li>
        <li><strong>Protected (<code>_</code>):</strong> Diterapkan pada <code>_id_produk</code>, <code>_nama_produk</code>, <code>_kategori</code>, dan <code>_deskripsi</code>.</li>
        <li><strong>Getter & Setter Ber-Validasi:</strong> Metode <code>set_stok(val)</code> dan <code>set_hpp(val)</code> memeriksa tipe dan batas nilai. Jika masukan bernilai negatif, sistem melempar <code>ValueError</code>. Metode <code>kurangi_stok(qty)</code> memverifikasi ketersediaan stok fisik sebelum transaksi disahkan.</li>
    </ul>

    <h2>2.2 Inheritance (Pewarisan Kelas)</h2>
    <p>
        Pewarisan diterapkan pada dua entitas utama:
    </p>
    <ol>
        <li><strong>Hierarki Produk Bakery:</strong> Kelas abstrak <code>ProdukBakery</code> diturunkan ke <code>CakeTart</code>, <code>PastryCroissant</code>, dan <code>DonatGourmet</code>.</li>
        <li><strong>Hierarki Transaksi Pesanan:</strong> Kelas abstrak <code>Pesanan</code> diturunkan ke <code>PesananDineInTakeaway</code>, <code>PesananDelivery</code>, dan <code>PesananCustomCatering</code>.</li>
    </ol>

    <h2>2.3 Polymorphism (Polimorfisme)</h2>
    <ul>
        <li><strong>Method Overriding:</strong>
            <ul>
                <li><code>hitung_harga_jual()</code>: Cake memperhitungkan diameter dan box eksklusif; Pastry memperhitungkan mentega Prancis Elle & Vire; Donat memperhitungkan jenis glaze dan filling.</li>
                <li><code>hitung_lama_simpan_hari()</code>: Cake tahan 3 hari di chiller; Pastry tahan 2 hari suhu ruang; Donat tahan 1 hari (freshly baked).</li>
            </ul>
        </li>
        <li><strong>Method Overloading:</strong>
            Metode <code>hitung_kalkulasi_pesanan()</code> pada <code>BakeryManager</code> mendukung pemanggilan dengan 1 parameter (subtotal), 2 parameter (subtotal, voucher), dan 3 parameter (subtotal, voucher, jarak delivery km).
        </li>
    </ul>

    <!-- =================================================================== -->
    <!-- BAB III: PERANCANGAN SISTEM & CLASS DIAGRAM -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB III: PERANCANGAN SISTEM & CLASS DIAGRAM</h1>

    <h2>3.1 Diagram Kelas UML (UML Class Diagram)</h2>
    <div class="image-container no-break">
        <img src="{img_class_diagram}" alt="UML Class Diagram Dapur Manis">
        <div class="image-caption">Gambar 3.1: Diagram Kelas UML Lengkap Sistem Dapur Manis Enterprise</div>
    </div>

    <!-- =================================================================== -->
    <!-- BAB IV: STRUKTUR DATA & ALGORITMA PENDUKUNG -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB IV: STRUKTUR DATA & ALGORITMA PENDUKUNG</h1>

    <h2>4.1 Graph & Algoritma Dijkstra (Rute Kurir Dapur Manis)</h2>
    <p>
        Memodelkan 9 titik lokasi strategis di Surabaya: Toko Dapur Manis Ketintang, Kampus UNESA Ketintang, Royal Plaza, Stasiun Wonokromo, Taman Bungkul, SUTOS, Kampus UNESA Lidah Wetan, Rungkut Sier, dan Gubeng Grand City. Algoritma Dijkstra mencari rute tercepat dan menghitung ongkos kirim delivery otomatis berbasis jarak tempuh (Rp 2.500/km).
    </p>

    <h2>4.2 Struktur Data Tree (Taksonomi Resep & Bahan Baku)</h2>
    <p>
        Mengklasifikasikan bahan baku bakery secara berjenjang menggunakan <code>ResepNode</code> dan <code>ResepBahanTree</code>, mencakup cabang Tepung Gandum, Dairy & Mentega Prancis, Pemanis, dan Topping Cokelat Belgia. Traversal <em>Pre-Order</em> memetakan pohon hierarki dan harga per gram secara presisi.
    </p>

    <!-- =================================================================== -->
    <!-- BAB V: IMPLEMENTASI FITUR & ANTARMUKA APLIKASI -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB V: IMPLEMENTASI FITUR & ANTARMUKA APLIKASI</h1>

    <h2>5.1 Modul Kasir POS & Katalog Menu</h2>
    <div class="image-container no-break">
        <img src="{img_pos}" alt="Kasir POS Dapur Manis">
        <div class="image-caption">Gambar 5.1: Antarmuka Kasir POS, Katalog Kue, dan Keranjang Belanja Dinamis</div>
    </div>

    <h2>5.2 Modul Antrean Dapur & Status Pesanan</h2>
    <div class="image-container no-break">
        <img src="{img_pesanan}" alt="Antrean Dapur">
        <div class="image-caption">Gambar 5.2: Antrean Dapur (Kitchen Display) Memantau Tahapan Baking Kue</div>
    </div>

    <div class="page-break"></div>
    <h2>5.3 Modul Rute Pengiriman Kurir (Algoritma Dijkstra)</h2>
    <div class="image-container no-break">
        <img src="{img_delivery}" alt="Rute Kurir Dijkstra">
        <div class="image-caption">Gambar 5.3: Kanvas Peta Rute Pengiriman Kurir Surabaya dengan Algoritma Dijkstra</div>
    </div>

    <h2>5.4 Modul Stok Produk & Struktur Tree Bahan Baku</h2>
    <div class="image-container no-break">
        <img src="{img_inventory}" alt="Stok & Tree Bahan">
        <div class="image-caption">Gambar 5.4: Pengelolaan Stok Gudang dan Visualisasi Pre-Order Tree Bahan Baku</div>
    </div>

    <div class="page-break"></div>
    <h2>5.5 Modul Finansial & Ekspor Data CSV / JSON</h2>
    <div class="image-container no-break">
        <img src="{img_finance}" alt="Finansial & Ekspor">
        <div class="image-caption">Gambar 5.5: Dashboard Finansial, Diagram Penjualan, dan Layanan Ekspor Berkas CSV & JSON</div>
    </div>

    <!-- =================================================================== -->
    <!-- BAB VI: KESIMPULAN & PEMBAGIAN TUGAS -->
    <!-- =================================================================== -->
    <div class="page-break"></div>
    <h1 class="section-title">BAB VI: KESIMPULAN & PEMBAGIAN TUGAS</h1>

    <h2>6.1 Kesimpulan</h2>
    <p>
        Aplikasi <strong>Dapur Manis Enterprise</strong> berhasil merealisasikan seluruh rubrik penilaian Ujian Akhir Semester mata kuliah Pemrograman Berorientasi Objek dengan bobot nilai maksimal:
    </p>
    <ul>
        <li>Konsep OOP (30%) diimplementasikan secara murni dengan pengujian 9/9 unit test lolos (100% OK).</li>
        <li>Struktur data Graph Dijkstra dan Tree Bahan Baku memberikan nilai inovasi fungsional nyata.</li>
        <li>Antarmuka Tkinter modern berpalet Burgundy & Warm Cream menghadirkan pengalaman pengguna yang elegan.</li>
    </ul>

    <h2>6.2 Matriks Pembagian Tugas Kelompok</h2>
    <table class="data-table">
        <thead>
            <tr>
                <th style="width: 8%; text-align: center;">No</th>
                <th style="width: 27%;">Nama & NIM</th>
                <th style="width: 25%;">Peran</th>
                <th style="width: 40%;">Rincian Kontribusi</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td style="text-align: center;">1</td>
                <td><strong>Dilla Angelina Damiri</strong><br><small>25091397095</small></td>
                <td>Lead OOP Architect</td>
                <td>Perancangan base class <code>ProdukBakery</code> & <code>Pesanan</code>, validasi enkapsulasi setter, dan implementasi unit test.</td>
            </tr>
            <tr>
                <td style="text-align: center;">2</td>
                <td><strong>Rafael Maulana</strong><br><small>25091397111</small></td>
                <td>Algorithm Engineer</td>
                <td>Pengembangan graf pengiriman rute Dijkstra Surabaya, struktur data Tree taksonomi resep, dan service ekspor CSV/JSON.</td>
            </tr>
            <tr>
                <td style="text-align: center;">3</td>
                <td><strong>Andrasena Nugraha</strong><br><small>25091397129</small></td>
                <td>Lead GUI & Integrator</td>
                <td>Pengembangan antarmuka POS Tkinter, visualisasi kanvas animasi rute, perancangan Diagram Kelas UML, dan penyusunan laporan PDF.</td>
            </tr>
        </tbody>
    </table>

</body>
</html>
"""
    return html


def convert_to_pdf():
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    html_content = generate_html_report()
    html_file = "docs/laporan_uas_pbo_dapurmanis.html"
    pdf_file = "docs/Laporan_UAS_PBO_DapurManis.pdf"

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content)

    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--allow-file-access-from-files",
        f"--print-to-pdf={os.path.abspath(pdf_file)}",
        "--no-pdf-header-footer",
        os.path.abspath(html_file)
    ]

    subprocess.run(cmd, capture_output=True)
    if os.path.exists(pdf_file):
        print(f"Laporan PDF Berhasil Dibuat: {pdf_file} ({os.path.getsize(pdf_file):,} bytes)")


if __name__ == "__main__":
    convert_to_pdf()

