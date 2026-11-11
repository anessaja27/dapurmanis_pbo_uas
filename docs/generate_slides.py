# ==============================================================================
# File: docs/generate_slides.py
# Deskripsi: Generator Slide Presentasi 16:9 Widescreen ke Format HTML & PDF
# Menggunakan Headless Google Chrome untuk presentasi resmi di depan dosen.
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
    img_dashboard = image_to_base64("docs/screenshots/01_dashboard.png")
    img_armada = image_to_base64("docs/screenshots/02_manajemen_armada.png")
    img_dispatch = image_to_base64("docs/screenshots/03_dispatch_peta_dijkstra.png")
    img_analytics = image_to_base64("docs/screenshots/04_analitik_tree_leaderboard.png")

    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <title>Slide Presentasi UAS PBO - EcoLogix UNESA</title>
    <style>
        @page {{
            size: 297mm 167mm; /* 16:9 Widescreen ratio */
            margin: 0;
        }}
        * {{
            box-sizing: border-box;
        }}
        body {{
            margin: 0;
            padding: 0;
            font-family: 'Segoe UI', Arial, sans-serif;
            background: #0f172a;
            color: #1e293b;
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
            border-bottom: 2px solid #e2e8f0;
            padding-bottom: 10px;
        }}
        .slide-header h2 {{
            margin: 0;
            font-size: 20pt;
            color: #047857;
            font-weight: 800;
        }}
        .slide-header .tag {{
            background: #d1fae5;
            color: #047857;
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
            border-top: 1px solid #e2e8f0;
            padding-top: 8px;
            display: flex;
            justify-content: space-between;
            font-size: 8.5pt;
            color: #64748b;
        }}

        /* COVER SLIDE */
        .slide-cover {{
            background: linear-gradient(135deg, #064e3b 0%, #0f172a 100%);
            color: #ffffff;
            justify-content: center;
            align-items: center;
            text-align: center;
            padding: 25mm 30mm;
        }}
        .cover-badge {{
            background: rgba(16, 185, 129, 0.2);
            color: #34d399;
            border: 1px solid #10b981;
            padding: 6px 18px;
            border-radius: 20px;
            font-weight: bold;
            font-size: 11pt;
            letter-spacing: 1px;
            margin-bottom: 20px;
            display: inline-block;
        }}
        .cover-h1 {{
            font-size: 32pt;
            font-weight: 900;
            margin: 0 0 10px 0;
            color: #ffffff;
            letter-spacing: -0.5px;
        }}
        .cover-sub {{
            font-size: 13pt;
            color: #93c5fd;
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
            color: #94a3b8;
        }}

        /* TWO COLUMNS */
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
            border: 1px solid #cbd5e1;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        }}

        /* CARDS & LISTS */
        .card-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 15px;
            margin-top: 15px;
            width: 100%;
        }}
        .mini-card {{
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-top: 4px solid #059669;
            padding: 14px 16px;
            border-radius: 6px;
        }}
        .mini-card h4 {{
            margin: 0 0 6px 0;
            color: #0f172a;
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
            background: #d1fae5;
            color: #047857;
            font-weight: bold;
            border-radius: 6px;
            padding: 4px 8px;
            font-size: 10pt;
            flex-shrink: 0;
        }}
        .point-text strong {{
            display: block;
            color: #0f172a;
            font-size: 11pt;
            margin-bottom: 2px;
        }}
        .point-text span {{
            color: #475569;
            font-size: 9.5pt;
            line-height: 1.4;
        }}
    </style>
</head>
<body>

    <!-- =============================================================== -->
    <!-- SLIDE 1: COVER -->
    <!-- =============================================================== -->
    <div class="slide slide-cover">
        <div class="cover-badge">PRESENTASI PROYEK AKHIR PBO (4 SKS)</div>
        <div class="cover-h1">🌿 EcoLogix UNESA</div>
        <div class="cover-sub">
            Sistem Manajemen Logistik Terpadu & Daur Ulang Kampus Ramah Lingkungan Berbasis Object-Oriented Programming (OOP) dan Navigasi Graf Dijkstra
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
        <div style="margin-top: 25px; font-size: 9.5pt; color: #94a3b8;">
            D4 Manajemen Informatika &bull; Fakultas Vokasi &bull; Universitas Negeri Surabaya &bull; Gasal 2025/2026
        </div>
    </div>

    <!-- =============================================================== -->
    <!-- SLIDE 2: LATAR BELAKANG & TUJUAN -->
    <!-- =============================================================== -->
    <div class="slide">
        <div class="slide-header">
            <h2>01. Latar Belakang & Urgensi Sistem</h2>
            <div class="tag">Problem Statement</div>
        </div>
        <div class="slide-content">
            <div class="col-left">
                <div class="point-item">
                    <div class="point-icon">🏛️</div>
                    <div class="point-text">
                        <strong>Komitmen UNESA Green Campus</strong>
                        <span>UNESA aktif mendorong mobilitas rendah emisi karbon dan pemilahan daur ulang berkelanjutan sesuai standar UI GreenMetric.</span>
                    </div>
                </div>
                <div class="point-item">
                    <div class="point-icon">⚠️</div>
                    <div class="point-text">
                        <strong>Sirkulasi Logistik Belum Teroptimasi</strong>
                        <span>Pengiriman berkas ujian, dokumen rektorat, sisa makanan kantin, dan E-waste lab seringkali tanpa perhitungan rute efisien, memboroskan bahan bakar dan emisi CO2.</span>
                    </div>
                </div>
                <div class="point-item">
                    <div class="point-icon">🎯</div>
                    <div class="point-text">
                        <strong>Solusi Terintegrasi EcoLogix</strong>
                        <span>Platform cerdas yang memadukan prinsip OOP murni, struktur data Graph rute Dijkstra, dan pohon taksonomi limbah untuk memonitor dampak lingkungan kampus.</span>
                    </div>
                </div>
            </div>
            <div class="col-right">
                <div class="mini-card" style="width: 100%; border-top-color: #059669; margin-bottom: 10px;">
                    <h4 style="color: #047857;">🌱 Target Dampak Keberlanjutan</h4>
                    <p>&bull; Reduksi jejak karbon hingga 85% dengan armada EV & sepeda kargo.<br>&bull; Optimasi waktu pengangkutan logistik antar-gedung.<br>&bull; Klasifikasi limbah bernilai ekonomi secara terstruktur.</p>
                </div>
                <div class="mini-card" style="width: 100%; border-top-color: #2563eb;">
                    <h4 style="color: #1d4ed8;">⚡ Penerapan Standar Kurikulum</h4>
                    <p>&bull; Memenuhi 100% rubrik OOP: Encapsulation, Inheritance, Polymorphism.<br>&bull; Mengimplementasikan algoritma graph & struktur data tree.</p>
                </div>
            </div>
        </div>
        <div class="slide-footer">
            <span>EcoLogix UNESA &bull; D4 Manajemen Informatika</span>
            <span>Slide 2 / 8</span>
        </div>
    </div>

    <!-- =============================================================== -->
    <!-- SLIDE 3: ARSITEKTUR & CLASS DIAGRAM -->
    <!-- =============================================================== -->
    <div class="slide">
        <div class="slide-header">
            <h2>02. Desain Arsitektur & UML Class Diagram</h2>
            <div class="tag">Arsitektur OOP</div>
        </div>
        <div class="slide-content">
            <div class="col-left" style="flex: 0.85;">
                <p style="font-size: 9.5pt; color: #475569; margin-top: 0;">Sistem dirancang modular menggunakan Layered Pattern yang memetakan relasi antar-kelas secara terstandarisasi:</p>
                <div class="point-item">
                    <div class="point-icon">1</div>
                    <div class="point-text">
                        <strong>Hierarki Pewarisan (Inheritance)</strong>
                        <span>Kelas induk abstrak <code>Armada</code> dan <code>PermintaanLayanan</code> menurunkan struktur ke child classes konkret.</span>
                    </div>
                </div>
                <div class="point-item">
                    <div class="point-icon">2</div>
                    <div class="point-text">
                        <strong>Controller Facade (Aggregation)</strong>
                        <span><code>LogisticsManager</code> mengelola koleksi armada, antrean tugas, peta graf, dan pohon kategori.</span>
                    </div>
                </div>
                <div class="point-item">
                    <div class="point-icon">3</div>
                    <div class="point-text">
                        <strong>Ekspor & Persistensi Mandiri</strong>
                        <span>Layanan <code>ReportService</code> mengekspor berkas audit CSV dan JSON terstruktur.</span>
                    </div>
                </div>
            </div>
            <div class="col-right" style="flex: 1.15;">
                <img src="{img_class_diagram}" class="col-img" alt="Class Diagram">
            </div>
        </div>
        <div class="slide-footer">
            <span>EcoLogix UNESA &bull; D4 Manajemen Informatika</span>
            <span>Slide 3 / 8</span>
        </div>
    </div>

    <!-- =============================================================== -->
    <!-- SLIDE 4: PENERAPAN OOP LENGKAP -->
    <!-- =============================================================== -->
    <div class="slide">
        <div class="slide-header">
            <h2>03. Implementasi Prinsip-Prinsip OOP</h2>
            <div class="tag">Core OOP Principles</div>
        </div>
        <div class="slide-content" style="flex-direction: column;">
            <div class="card-grid">
                <div class="mini-card" style="border-top-color: #059669;">
                    <h4>🔒 Encapsulation (10%)</h4>
                    <p>
                        <strong>Data Protection:</strong><br>
                        &bull; Atribut privat (<code>__kapasitas_maksimal_kg</code>, <code>__biaya_dasar_km</code>, <code>__persentase_baterai</code>).<br>
                        &bull; Atribut terlindung (<code>_id_armada</code>, <code>_lokasi</code>).<br>
                        &bull; Setter publik dengan validasi ketat melempar <code>ValueError</code> jika input negatif/cacat.
                    </p>
                </div>
                <div class="mini-card" style="border-top-color: #2563eb;">
                    <h4>🧬 Inheritance (10%)</h4>
                    <p>
                        <strong>Code Reuse & Extension:</strong><br>
                        &bull; <code>Armada</code> &rarr; <code>KendaraanListrik</code> (baterai kWh), <code>SepedaKargo</code> (pedal assist), <code>TrukDaurUlang</code> (kompaktor hidrolik).<br>
                        &bull; <code>PermintaanLayanan</code> &rarr; <code>Reguler</code>, <code>Express Prioritas</code>, dan <code>Khusus B3/E-Waste</code>.
                    </p>
                </div>
                <div class="mini-card" style="border-top-color: #d97706;">
                    <h4>🔄 Polymorphism (10%)</h4>
                    <p>
                        <strong>Overriding & Overloading:</strong><br>
                        &bull; <em>Overriding:</em> <code>hitung_biaya_operasional()</code> & <code>hitung_emisi_karbon()</code> memiliki formula spesifik per kendaraan.<br>
                        &bull; <em>Overloading:</em> <code>hitung_estimasi()</code> mendukung 1, 2, atau 3 parameter dinamis.
                    </p>
                </div>
            </div>
            <div style="background: #f1f5f9; border-radius: 6px; padding: 10px 14px; margin-top: 15px; font-size: 9pt; color: #334155;">
                💡 <strong>Hasil Pengujian Unit:</strong> Seluruh konsep OOP telah divalidasi melalui <code>test_oop_principles.py</code> dengan 10 skenario assert otomatis (100% Passed).
            </div>
        </div>
        <div class="slide-footer">
            <span>EcoLogix UNESA &bull; D4 Manajemen Informatika</span>
            <span>Slide 4 / 8</span>
        </div>
    </div>

    <!-- =============================================================== -->
    <!-- SLIDE 5: STRUKTUR DATA & ALGORITMA -->
    <!-- =============================================================== -->
    <div class="slide">
        <div class="slide-header">
            <h2>04. Struktur Data & Algoritma Pendukung</h2>
            <div class="tag">Graph Dijkstra & Tree</div>
        </div>
        <div class="slide-content">
            <div class="col-left">
                <div class="mini-card" style="border-top-color: #db2777; margin-bottom: 12px;">
                    <h4 style="color: #be185d;">🌐 Graph & Algoritma Dijkstra</h4>
                    <p>
                        &bull; <strong>9 Nodes Gedung:</strong> Gedung K10 Vokasi (D4 MI), Rektorat, Lab FT, Danau, Perpustakaan, TPST, dll.<br>
                        &bull; <strong>13 Edges Jalan:</strong> Dilengkapi bobot jarak (km) dan tipe koridor (<em>pedestrian</em>, <em>jalan_kampus</em>, <em>jalan_utama</em>).<br>
                        &bull; <strong>Constraint Routing:</strong> Truk besar dibatasi hanya jalan utama, sepeda dapat melintasi lorong pedestrian pejalan kaki.
                    </p>
                </div>
                <div class="mini-card" style="border-top-color: #7c3aed;">
                    <h4 style="color: #6d28d9;">🌳 Struktur Data Tree (Pohon Kategori)</h4>
                    <p>
                        &bull; Taksonomi hierarki 3 tingkat klasifikasi material daur ulang.<br>
                        &bull; <strong>Leaf Nodes:</strong> Menyimpan nilai ekonomi (Rp/kg) dan koefisien reduksi CO2.<br>
                        &bull; <strong>Traversal:</strong> Menggunakan <em>Pre-Order Traversal</em> dan <em>Depth-First Search</em> untuk pencarian instan.
                    </p>
                </div>
            </div>
            <div class="col-right">
                <img src="{img_analytics}" class="col-img" alt="Analytics & Tree Screenshot">
            </div>
        </div>
        <div class="slide-footer">
            <span>EcoLogix UNESA &bull; D4 Manajemen Informatika</span>
            <span>Slide 5 / 8</span>
        </div>
    </div>

    <!-- =============================================================== -->
    <!-- SLIDE 6: DEMO FITUR APLIKASI -->
    <!-- =============================================================== -->
    <div class="slide">
        <div class="slide-header">
            <h2>05. Antarmuka Pengguna & Fitur Interaktif</h2>
            <div class="tag">Live UI Demo</div>
        </div>
        <div class="slide-content">
            <div class="col-left">
                <div class="point-item">
                    <div class="point-icon">📊</div>
                    <div class="point-text">
                        <strong>Dashboard Utama & Metrik KPI</strong>
                        <span>Menampilkan total karbon dihemat (kg CO2), pohon setara yang diselamatkan, total trip sukses, dan rasio armada siap operasi.</span>
                    </div>
                </div>
                <div class="point-item">
                    <div class="point-icon">🗺️</div>
                    <div class="point-text">
                        <strong>Kanvas Peta Interaktif & Animasi</strong>
                        <span>Rute hasil kalkulasi Dijkstra ditandai garis hijau tebal bercahaya, dilengkapi tombol simulasi pergerakan armada secara real-time.</span>
                    </div>
                </div>
                <div class="point-item">
                    <div class="point-icon">🏆</div>
                    <div class="point-text">
                        <strong>Leaderboard Driver & Ekspor Data</strong>
                        <span>Peringkat supir terhijau dengan rating bintang, grafik emisi, serta tombol satu klik ekspor ke format CSV dan JSON.</span>
                    </div>
                </div>
            </div>
            <div class="col-right">
                <img src="{img_dispatch}" class="col-img" alt="Dispatch Map Screenshot">
            </div>
        </div>
        <div class="slide-footer">
            <span>EcoLogix UNESA &bull; D4 Manajemen Informatika</span>
            <span>Slide 6 / 8</span>
        </div>
    </div>

    <!-- =============================================================== -->
    <!-- SLIDE 7: KESIMPULAN & PEMBAGIAN KERJA -->
    <!-- =============================================================== -->
    <div class="slide">
        <div class="slide-header">
            <h2>06. Matriks Kolaborasi Kelompok</h2>
            <div class="tag">Team Contributions</div>
        </div>
        <div class="slide-content" style="flex-direction: column;">
            <div class="card-grid">
                <div class="mini-card" style="border-top-color: #059669;">
                    <h4>Dilla Angelina Damiri</h4>
                    <p style="color: #64748b; font-size: 8pt; margin-bottom: 6px;">NIM: 25091397095</p>
                    <p>
                        <strong>Lead OOP Architect:</strong><br>
                        &bull; Perancangan base class <code>Armada</code> & <code>PermintaanLayanan</code>.<br>
                        &bull; Implementasi validasi enkapsulasi data.<br>
                        &bull; Penyusunan unit testing OOP.
                    </p>
                </div>
                <div class="mini-card" style="border-top-color: #2563eb;">
                    <h4>Rafael Maulana</h4>
                    <p style="color: #64748b; font-size: 8pt; margin-bottom: 6px;">NIM: 25091397111</p>
                    <p>
                        <strong>Algorithm Engineer:</strong><br>
                        &bull; Pembangunan graf kampus & algoritma Dijkstra.<br>
                        &bull; Implementasi pohon taksonomi limbah (Tree).<br>
                        &bull; Pembuatan service ekspor CSV & JSON.
                    </p>
                </div>
                <div class="mini-card" style="border-top-color: #d97706;">
                    <h4>Andrasena Nugraha</h4>
                    <p style="color: #64748b; font-size: 8pt; margin-bottom: 6px;">NIM: 25091397129</p>
                    <p>
                        <strong>Lead GUI & Integrator:</strong><br>
                        &bull; Pengembangan antarmuka desktop modern Tkinter.<br>
                        &bull; Pembuatan visualisasi peta kanvas & animasi.<br>
                        &bull; Perancangan diagram kelas UML & laporan PDF.
                    </p>
                </div>
            </div>
            <div style="margin-top: 15px; background: #ecfdf5; border: 1px solid #a7f3d0; border-radius: 6px; padding: 10px 14px; font-size: 9pt; color: #065f46;">
                ✅ <strong>Status Proyek:</strong> Seluruh instruksi UAS telah diselesaikan lengkap beserta repositori Git terstruktur, laporan akademik PDF, dan bahan presentasi.
            </div>
        </div>
        <div class="slide-footer">
            <span>EcoLogix UNESA &bull; D4 Manajemen Informatika</span>
            <span>Slide 7 / 8</span>
        </div>
    </div>

    <!-- =============================================================== -->
    <!-- SLIDE 8: PENUTUP & QnA -->
    <!-- =============================================================== -->
    <div class="slide slide-cover" style="text-align: center;">
        <div class="cover-badge" style="background: rgba(56, 189, 248, 0.2); color: #38bdf8; border-color: #38bdf8;">TERIMA KASIH</div>
        <div class="cover-h1" style="font-size: 36pt;">Sesi Tanya Jawab (Q&A)</div>
        <div class="cover-sub" style="margin-bottom: 25px;">
            Kami siap mendemonstrasikan kode program dan menjawab pertanyaan Bapak/Ibu Dosen Penguji.
        </div>
        <div style="font-size: 11pt; color: #cbd5e1; line-height: 1.6;">
            <strong>EcoLogix UNESA: Bersama Mewujudkan Kampus Hijau Rendah Karbon</strong><br>
            <span style="color: #94a3b8; font-size: 9.5pt;">Program Studi Sarjana Terapan (D4) Manajemen Informatika &bull; Fakultas Vokasi UNESA</span>
        </div>
    </div>

</body>
</html>
"""
    return html


def convert_slides_to_pdf(html_path: str, pdf_path: str) -> bool:
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome_path):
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

    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.returncode == 0 and os.path.exists(abs_pdf)


def main():
    html_content = generate_slides_html()
    html_file = "docs/slide_presentasi.html"
    pdf_file = "docs/Slide_Presentasi_EcoLogix.pdf"

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Slide HTML ditulis ke: {html_file}")

    if convert_slides_to_pdf(html_file, pdf_file):
        print(f"Slide PDF 16:9 Berhasil Dibuat: {pdf_file} ({os.path.getsize(pdf_file):,} bytes)")


if __name__ == "__main__":
    main()

