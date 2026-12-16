# ==============================================================================
# File: docs/generate_slides.py
# Deskripsi: Generator Slide Presentasi 16:9 Widescreen untuk Dapur Manis Enterprise.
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


def generate_slides_html() -> str:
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
    <title>Slide Presentasi UAS PBO - Dapur Manis Enterprise</title>
    <style>
        @page {{
            size: 297mm 167mm; /* 16:9 Widescreen */
            margin: 0;
        }}
        * {{
            box-sizing: border-box;
        }}
        body {{
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Arial, sans-serif;
            background: #2a1518;
            color: #2b1810;
        }}
        .slide {{
            width: 297mm;
            height: 167mm;
            page-break-after: always;
            position: relative;
            background: #ffffff;
            overflow: hidden;
            padding: 20mm 24mm 16mm 24mm;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
        }}
        .slide-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 2px solid #ebdcd0;
            padding-bottom: 10px;
        }}
        .slide-header h2 {{
            margin: 0;
            font-size: 20pt;
            color: #800020;
            font-weight: 800;
        }}
        .slide-header .tag {{
            background: #fbeae8;
            color: #800020;
            padding: 4px 12px;
            border-radius: 12px;
            font-size: 9.5pt;
            font-weight: bold;
        }}
        .slide-content {{
            flex: 1;
            margin-top: 15px;
            display: flex;
            gap: 20px;
        }}
        .slide-footer {{
            border-top: 1px solid #ebdcd0;
            padding-top: 8px;
            display: flex;
            justify-content: space-between;
            font-size: 8.5pt;
            color: #7c6a62;
        }}

        /* COVER SLIDE */
        .slide-cover {{
            background: linear-gradient(135deg, #4a0e17 0%, #2a1518 100%);
            color: #ffffff;
            justify-content: center;
            align-items: center;
            text-align: center;
            padding: 25mm 30mm;
        }}
        .cover-badge {{
            background: rgba(212, 175, 55, 0.2);
            color: #f3d8a8;
            border: 1px solid #d4af37;
            padding: 6px 18px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 11pt;
            margin-bottom: 20px;
            display: inline-block;
        }}
        .cover-h1 {{
            font-size: 32pt;
            font-weight: 900;
            margin: 0 0 10px 0;
            color: #ffffff;
        }}
        .cover-sub {{
            font-size: 13pt;
            color: #fce7f3;
            max-width: 750px;
            line-height: 1.4;
            margin-bottom: 30px;
        }}
        .cover-team {{
            display: flex;
            gap: 20px;
            justify-content: center;
            margin-top: 20px;
        }}
        .team-pill {{
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.15);
            padding: 10px 18px;
            border-radius: 8px;
            text-align: left;
        }}
        .team-pill strong {{
            display: block;
            font-size: 10.5pt;
            color: #f8fafc;
        }}
        .team-pill span {{
            font-size: 8.5pt;
            color: #f3d8a8;
        }}

        .col-left {{
            flex: 1.1;
        }}
        .col-right {{
            flex: 0.9;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
        }}
        .col-img {{
            max-width: 100%;
            max-height: 105mm;
            border-radius: 8px;
            border: 1px solid #ebdcd0;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        }}

        .card-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-top: 15px;
            width: 100%;
        }}
        .mini-card {{
            background: #faf4ed;
            border: 1px solid #ebdcd0;
            border-top: 4px solid #800020;
            padding: 14px 16px;
            border-radius: 6px;
        }}
        .mini-card h4 {{
            margin: 0 0 6px 0;
            color: #800020;
            font-size: 11pt;
        }}
        .mini-card p {{
            margin: 0;
            font-size: 9pt;
            color: #475569;
            line-height: 1.4;
        }}

        .point-item {{
            display: flex;
            align-items: flex-start;
            gap: 12px;
            margin-bottom: 12px;
        }}
        .point-icon {{
            background: #fbeae8;
            color: #800020;
            font-weight: bold;
            border-radius: 6px;
            padding: 4px 8px;
            font-size: 10pt;
            flex-shrink: 0;
        }}
        .point-text strong {{
            display: block;
            color: #2b1810;
            font-size: 11pt;
            margin-bottom: 2px;
        }}
        .point-text span {{
            color: #7c6a62;
            font-size: 9.5pt;
            line-height: 1.4;
        }}
    </style>
</head>
<body>

    <!-- SLIDE 1: COVER -->
    <div class="slide slide-cover">
        <div class="cover-badge">PRESENTASI PROYEK AKHIR PBO (4 SKS)</div>
        <div class="cover-h1">🥐 Dapur Manis Enterprise</div>
        <div class="cover-sub">
            Sistem Informasi Manajemen Bakery, Smart Point of Sale (POS), Navigasi Kurir Dijkstra, dan Taksonomi Resep Bahan Berbasis OOP
        </div>
        <div class="cover-team">
            <div class="team-pill">
                <strong>Dilla Angelina Damiri</strong>
                <span>NIM: 25091397095</span>
            </div>
            <div class="team-pill">
                <strong>Rafael Maulana</strong>
                <span>NIM: 25091397111</span>
            </div>
            <div class="team-pill">
                <strong>Andrasena Nugraha</strong>
                <span>NIM: 25091397129</span>
            </div>
        </div>
        <div style="margin-top: 25px; font-size: 9.5pt; color: #f3d8a8;">
            D4 Manajemen Informatika &bull; Fakultas Vokasi &bull; Universitas Negeri Surabaya &bull; Gasal 2025/2026
        </div>
    </div>

    <!-- SLIDE 2: CLASS DIAGRAM -->
    <div class="slide">
        <div class="slide-header">
            <h2>01. Desain Arsitektur & UML Class Diagram</h2>
            <div class="tag">Arsitektur OOP</div>
        </div>
        <div class="slide-content">
            <div class="col-left" style="flex: 0.85;">
                <div class="point-item">
                    <div class="point-icon">1</div>
                    <div class="point-text">
                        <strong>Hierarki Produk (Inheritance)</strong>
                        <span><code>ProdukBakery</code> &rarr; <code>CakeTart</code>, <code>PastryCroissant</code>, dan <code>DonatGourmet</code>.</span>
                    </div>
                </div>
                <div class="point-item">
                    <div class="point-icon">2</div>
                    <div class="point-text">
                        <strong>Hierarki Pesanan (Inheritance)</strong>
                        <span><code>Pesanan</code> &rarr; <code>Takeaway</code>, <code>Delivery</code>, dan <code>Custom Catering</code>.</span>
                    </div>
                </div>
                <div class="point-item">
                    <div class="point-icon">3</div>
                    <div class="point-text">
                        <strong>Controller Facade & Ekspor</strong>
                        <span><code>BakeryManager</code> mengelola transaksi, stok gudang, dan ekspor CSV/JSON.</span>
                    </div>
                </div>
            </div>
            <div class="col-right" style="flex: 1.15;">
                <img src="{img_class_diagram}" class="col-img" alt="Class Diagram">
            </div>
        </div>
        <div class="slide-footer">
            <span>Dapur Manis Enterprise &bull; D4 Manajemen Informatika</span>
            <span>Slide 2 / 6</span>
        </div>
    </div>

    <!-- SLIDE 3: OOP IMPLEMENTATION -->
    <div class="slide">
        <div class="slide-header">
            <h2>02. Implementasi Prinsip-Prinsip OOP</h2>
            <div class="tag">Core OOP Principles</div>
        </div>
        <div class="slide-content" style="flex-direction: column;">
            <div class="card-grid">
                <div class="mini-card">
                    <h4>🔒 Encapsulation (10%)</h4>
                    <p>
                        <strong>Data Protection:</strong><br>
                        &bull; Atribut privat (<code>__hpp</code>, <code>__stok</code>, <code>__margin</code>).<br>
                        &bull; Setter publik dengan validasi ketat menolak nilai minus atau stok tidak cukup.<br>
                        &bull; Exception handling menggunakan <code>ValueError</code>.
                    </p>
                </div>
                <div class="mini-card">
                    <h4>🧬 Inheritance (10%)</h4>
                    <p>
                        <strong>Pewarisan Kelas:</strong><br>
                        &bull; Kelas induk abstrak <code>ProdukBakery</code> dan <code>Pesanan</code>.<br>
                        &bull; Subclass memperluas atribut: diameter cake, layer butter croissant, glaze donat.
                    </p>
                </div>
                <div class="mini-card">
                    <h4>🔄 Polymorphism (10%)</h4>
                    <p>
                        <strong>Overriding & Overloading:</strong><br>
                        &bull; <em>Overriding:</em> <code>hitung_harga_jual()</code> & masa simpan kedaluwarsa unik per kategori.<br>
                        &bull; <em>Overloading:</em> <code>hitung_kalkulasi_pesanan()</code> (1, 2, atau 3 parameter).
                    </p>
                </div>
            </div>
            <div style="background: #faf4ed; border-radius: 6px; padding: 10px 14px; margin-top: 15px; font-size: 9pt; color: #78350f;">
                💡 <strong>Pengujian Otomatis:</strong> 9 Unit Tests (100% Passed) menguji enkapsulasi, polimorfisme, dan hierarki pewarisan.
            </div>
        </div>
        <div class="slide-footer">
            <span>Dapur Manis Enterprise &bull; D4 Manajemen Informatika</span>
            <span>Slide 3 / 6</span>
        </div>
    </div>

    <!-- SLIDE 4: GRAPH & TREE -->
    <div class="slide">
        <div class="slide-header">
            <h2>03. Struktur Data Graph Dijkstra & Tree Resep</h2>
            <div class="tag">Graph & Tree Data Structure</div>
        </div>
        <div class="slide-content">
            <div class="col-left">
                <div class="mini-card" style="margin-bottom: 12px;">
                    <h4>🌐 Graph & Algoritma Dijkstra</h4>
                    <p>
                        &bull; <strong>9 Titik Lokasi Surabaya:</strong> Toko Ketintang, UNESA, Royal Plaza, Stasiun Wonokromo, Taman Bungkul, dll.<br>
                        &bull; Menghitung rute tercepat kurir motor dan kalkulasi ongkos kirim otomatis (Rp 2.500/km).
                    </p>
                </div>
                <div class="mini-card">
                    <h4>🌳 Tree Taksonomi Resep Bahan</h4>
                    <p>
                        &bull; Struktur pohon hierarki bahan baku: Gandum, Dairy Mentega Prancis, Pemanis, Cokelat Belgia.<br>
                        &bull; Traversal <em>Pre-Order</em> memetakan formula dan harga per gram bahan baku.
                    </p>
                </div>
            </div>
            <div class="col-right">
                <img src="{img_delivery}" class="col-img" alt="Delivery Dijkstra">
            </div>
        </div>
        <div class="slide-footer">
            <span>Dapur Manis Enterprise &bull; D4 Manajemen Informatika</span>
            <span>Slide 4 / 6</span>
        </div>
    </div>

    <!-- SLIDE 5: LIVE UI DEMO -->
    <div class="slide">
        <div class="slide-header">
            <h2>04. Antarmuka Kasir POS & Antrean Dapur</h2>
            <div class="tag">Live UI Demo</div>
        </div>
        <div class="slide-content">
            <div class="col-left">
                <div class="point-item">
                    <div class="point-icon">🥐</div>
                    <div class="point-text">
                        <strong>Kasir POS & Smart Voucher</strong>
                        <span>Pilihan menu Cake, Croissant, dan Donat, dilengkapi sistem voucher pintar (`MANISBARU`, `PAGIMANIS`, dll).</span>
                    </div>
                </div>
                <div class="point-item">
                    <div class="point-icon">👩‍🍳</div>
                    <div class="point-text">
                        <strong>Pipeline Antrean Dapur</strong>
                        <span>Status transaksi real-time: Menunggu, Sedang Dipanggang, Siap Kirim, hingga Selesai.</span>
                    </div>
                </div>
                <div class="point-item">
                    <div class="point-icon">📊</div>
                    <div class="point-text">
                        <strong>Laporan Finansial & Ekspor Data</strong>
                        <span>Diagram omzet penjualan kategori dan fitur ekspor satu-klik berkas CSV dan JSON.</span>
                    </div>
                </div>
            </div>
            <div class="col-right">
                <img src="{img_pos}" class="col-img" alt="POS Screenshot">
            </div>
        </div>
        <div class="slide-footer">
            <span>Dapur Manis Enterprise &bull; D4 Manajemen Informatika</span>
            <span>Slide 5 / 6</span>
        </div>
    </div>

    <!-- SLIDE 6: PENUTUP -->
    <div class="slide slide-cover">
        <div class="cover-badge">TERIMA KASIH</div>
        <div class="cover-h1">Sesi Tanya Jawab (Q&A)</div>
        <div class="cover-sub" style="margin-bottom: 25px;">
            Kami siap mendemonstrasikan kode program dan menjawab pertanyaan Bapak/Ibu Dosen Penguji.
        </div>
        <div style="font-size: 11pt; color: #fce7f3; line-height: 1.6;">
            <strong>Dapur Manis Enterprise: Solusi Bakery Cerdas Berbasis OOP & Navigasi Graf</strong><br>
            <span style="color: #f3d8a8; font-size: 9.5pt;">D4 Manajemen Informatika &bull; Fakultas Vokasi Universitas Negeri Surabaya</span>
        </div>
    </div>

</body>
</html>
"""
    return html


def convert_to_pdf():
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    html_content = generate_slides_html()
    html_file = "docs/slide_presentasi.html"
    pdf_file = "docs/Slide_Presentasi_DapurManis.pdf"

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
        print(f"Slide PDF 16:9 Berhasil Dibuat: {pdf_file} ({os.path.getsize(pdf_file):,} bytes)")


if __name__ == "__main__":
    convert_to_pdf()

