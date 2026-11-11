# ==============================================================================
# File: gui/dispatch_view.py
# Deskripsi: Tampilan Dispatch Logistik & Visualisasi Peta Graf Interaktif Kampus UNESA.
# Menampilkan implementasi Algoritma Dijkstra, Polimorfisme, dan Animasi Canvas.
# ==============================================================================

import tkinter as tk
from tkinter import ttk, messagebox
import time
from typing import List, Tuple, Optional

from services.logistics_manager import LogisticsManager
from models.layanan import PermintaanReguler, PermintaanExpress, PermintaanKhususB3
from gui import theme


class DispatchView(tk.Frame):
    """
    Panel Antarmuka Dispatch Pengiriman dengan Kanvas Graf Interaktif & Estimator Cerdas.
    """

    def __init__(self, parent: tk.Widget, manager: LogisticsManager):
        super().__init__(parent, bg=theme.BG_MAIN)
        self.manager = manager
        self.active_path: List[str] = []
        self.animasi_id = None

        self._bangun_tampilan()
        self.gambar_peta_kampus()
        self.perbarui_dropdown_armada_operator()

    def _bangun_tampilan(self) -> None:
        # Kontainer Utama: 2 Kolom (Kiri: Form Input & Estimator, Kanan: Peta Canvas Interaktif)
        top_frame = tk.Frame(self, bg=theme.BG_CARD, padx=20, pady=12, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        top_frame.pack(fill=tk.X, padx=20, pady=(15, 10))

        tk.Label(
            top_frame,
            text="🗺️ Dispatch Logistik & Navigasi Algoritma Dijkstra",
            font=(theme.FONT_FAMILY, 13, "bold"),
            bg=theme.BG_CARD,
            fg=theme.TEXT_DARK
        ).pack(anchor="w")

        tk.Label(
            top_frame,
            text="Perhitungan Jalur Terpendek Graf Kampus, Reduksi Emisi Polimorfik, dan Simulasi Animasi Armada",
            font=(theme.FONT_FAMILY, 9),
            bg=theme.BG_CARD,
            fg=theme.TEXT_MUTED
        ).pack(anchor="w", pady=(2, 0))

        # Kontainer 2 Kolom
        main_split = tk.Frame(self, bg=theme.BG_MAIN)
        main_split.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))

        # ======================================================================
        # KOLOM KIRI: FORM PERMINTAAN & ESTIMATOR OVERLOADING
        # ======================================================================
        left_panel = tk.Frame(main_split, bg=theme.BG_CARD, width=380, padx=16, pady=12,
                              highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 12))
        left_panel.pack_propagate(False)

        tk.Label(left_panel, text="Buat Permintaan Layanan Baru", font=(theme.FONT_FAMILY, 10, "bold"),
                 bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(anchor="w", pady=(0, 8))

        form_grid = tk.Frame(left_panel, bg=theme.BG_CARD)
        form_grid.pack(fill=tk.X)

        # 1. Pengirim
        tk.Label(form_grid, text="Nama Pengirim:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=0, column=0, sticky="w", pady=2)
        self.ent_pengirim = ttk.Entry(form_grid)
        self.ent_pengirim.insert(0, "Lab D4 Manajemen Informatika")
        self.ent_pengirim.grid(row=0, column=1, sticky="ew", pady=2)

        # 2. Asal Gedung
        tk.Label(form_grid, text="Gedung Asal:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=1, column=0, sticky="w", pady=2)
        self.var_asal = tk.StringVar(value="Gedung K10 Vokasi (D4 MI)")
        self.cb_asal = ttk.Combobox(form_grid, textvariable=self.var_asal, values=self.manager.graph.get_semua_lokasi(), state="readonly")
        self.cb_asal.grid(row=1, column=1, sticky="ew", pady=2)
        self.cb_asal.bind("<<ComboboxSelected>>", lambda e: self.update_rute_preview())

        # 3. Tujuan Gedung
        tk.Label(form_grid, text="Gedung Tujuan:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=2, column=0, sticky="w", pady=2)
        self.var_tujuan = tk.StringVar(value="TPST & Bank Sampah Terpadu")
        self.cb_tujuan = ttk.Combobox(form_grid, textvariable=self.var_tujuan, values=self.manager.graph.get_semua_lokasi(), state="readonly")
        self.cb_tujuan.grid(row=2, column=1, sticky="ew", pady=2)
        self.cb_tujuan.bind("<<ComboboxSelected>>", lambda e: self.update_rute_preview())

        # 4. Kategori Daur Ulang (Dari Tree)
        tk.Label(form_grid, text="Kategori (Tree):", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=3, column=0, sticky="w", pady=2)
        self.var_kategori = tk.StringVar()
        opsi_tree = self.manager.tree_kategori.get_daftar_kategori_pilihan()
        self.cb_kategori = ttk.Combobox(form_grid, textvariable=self.var_kategori, values=opsi_tree, state="readonly")
        if opsi_tree:
            self.cb_kategori.current(0)
        self.cb_kategori.grid(row=3, column=1, sticky="ew", pady=2)

        # 5. Berat Muatan (kg)
        tk.Label(form_grid, text="Muatan (kg):", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=4, column=0, sticky="w", pady=2)
        self.ent_berat = ttk.Entry(form_grid)
        self.ent_berat.insert(0, "25.0")
        self.ent_berat.grid(row=4, column=1, sticky="ew", pady=2)
        self.ent_berat.bind("<KeyRelease>", lambda e: self.update_rute_preview())

        # 6. Tipe Layanan (Inheritance)
        tk.Label(form_grid, text="Tipe Layanan:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=5, column=0, sticky="w", pady=2)
        self.var_tipe_layanan = tk.StringVar(value="Reguler")
        self.cb_tipe_layanan = ttk.Combobox(form_grid, textvariable=self.var_tipe_layanan, 
                                            values=["Reguler", "Express Prioritas", "Khusus B3 / E-Waste"], state="readonly")
        self.cb_tipe_layanan.grid(row=5, column=1, sticky="ew", pady=2)

        # 7. Pilih Armada
        tk.Label(form_grid, text="Pilih Armada:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=6, column=0, sticky="w", pady=2)
        self.var_armada = tk.StringVar()
        self.cb_armada = ttk.Combobox(form_grid, textvariable=self.var_armada, state="readonly")
        self.cb_armada.grid(row=6, column=1, sticky="ew", pady=2)
        self.cb_armada.bind("<<ComboboxSelected>>", lambda e: self.update_rute_preview())

        # 8. Pilih Operator
        tk.Label(form_grid, text="Pilih Driver:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=7, column=0, sticky="w", pady=2)
        self.var_operator = tk.StringVar()
        self.cb_operator = ttk.Combobox(form_grid, textvariable=self.var_operator, state="readonly")
        self.cb_operator.grid(row=7, column=1, sticky="ew", pady=2)

        form_grid.columnconfigure(1, weight=1)

        # Kotak Preview Estimator (Polymorphism & Method Overloading)
        estimasi_box = tk.LabelFrame(left_panel, text="Estimasi Cerdas (Method Overloading)", font=(theme.FONT_FAMILY, 8, "bold"),
                                     bg=theme.BG_CARD, fg=theme.PRIMARY_DARK, padx=8, pady=6)
        estimasi_box.pack(fill=tk.X, pady=10)

        self.lbl_estimasi_jarak = tk.Label(estimasi_box, text="Jarak Rute: - km", font=(theme.FONT_FAMILY, 8), bg=theme.BG_CARD, fg=theme.TEXT_DARK)
        self.lbl_estimasi_jarak.pack(anchor="w")

        self.lbl_estimasi_biaya = tk.Label(estimasi_box, text="Estimasi Biaya: Rp -", font=(theme.FONT_FAMILY, 8), bg=theme.BG_CARD, fg=theme.TEXT_DARK)
        self.lbl_estimasi_biaya.pack(anchor="w")

        self.lbl_estimasi_emisi = tk.Label(estimasi_box, text="Reduksi Emisi: - kg CO2", font=(theme.FONT_FAMILY, 8), bg=theme.BG_CARD, fg=theme.PRIMARY)
        self.lbl_estimasi_emisi.pack(anchor="w")

        self.lbl_estimasi_tipe = tk.Label(estimasi_box, text="Mode: Parameter Tunggal", font=(theme.FONT_FAMILY, 7, "italic"), bg=theme.BG_CARD, fg=theme.TEXT_MUTED)
        self.lbl_estimasi_tipe.pack(anchor="w")

        # Tombol Aksi
        self.btn_dispatch = tk.Button(
            left_panel, text="🚀 Jalankan Dispatch Sekarang", bg=theme.PRIMARY, fg="white",
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=10, pady=8,
            command=self._aksi_jalankan_dispatch
        )
        self.btn_dispatch.pack(fill=tk.X, pady=(5, 4))

        self.btn_animasi = tk.Button(
            left_panel, text="▶️ Simulasikan Pergerakan Armada", bg="#e2e8f0", fg=theme.TEXT_DARK,
            font=(theme.FONT_FAMILY, 8, "bold"), relief="flat", padx=8, pady=6,
            command=self._mulai_animasi_pergerakan
        )
        self.btn_animasi.pack(fill=tk.X)

        # ======================================================================
        # KOLOM KANAN: KANVAS PETA GRAF INTERAKTIF KAMPUS
        # ======================================================================
        right_panel = tk.Frame(main_split, bg=theme.BG_CARD, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        map_header = tk.Frame(right_panel, bg=theme.BG_CARD, padx=12, pady=6)
        map_header.pack(fill=tk.X)

        tk.Label(map_header, text="Peta Rute Graf Kampus UNESA Ketintang", font=(theme.FONT_FAMILY, 9, "bold"),
                 bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(side=tk.LEFT)

        self.lbl_rute_info = tk.Label(map_header, text="Rute: Siap dihitung", font=(theme.FONT_FAMILY, 8),
                                      bg=theme.BG_CARD, fg=theme.PRIMARY_DARK)
        self.lbl_rute_info.pack(side=tk.RIGHT)

        # Kanvas Peta
        self.canvas = tk.Canvas(right_panel, bg="#f8fafc", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

    def perbarui_dropdown_armada_operator(self) -> None:
        """Memperbarui daftar armada dan operator yang tersedia di combobox."""
        armada_opts = [f"{a.id_armada} - {a.nama_kendaraan} ({a.get_tipe_armada()})" for a in self.manager.daftar_armada]
        self.cb_armada["values"] = armada_opts
        if armada_opts:
            self.cb_armada.current(0)

        op_opts = [f"{op.id_operator} - {op.nama} (⭐ {op.rating_hijau})" for op in self.manager.daftar_operator]
        self.cb_operator["values"] = op_opts
        if op_opts:
            self.cb_operator.current(0)

        self.update_rute_preview()

    def gambar_peta_kampus(self) -> None:
        """Menggambar seluruh node gedung dan jalur jalan pada canvas Tkinter."""
        self.canvas.delete("all")

        # Ambil skala kanvas
        nodes = self.manager.graph.nodes
        adj = self.manager.graph.adj_list

        # Skala koordinat agar pas di canvas
        scale_x = 1.15
        scale_y = 1.05
        offset_x = 30
        offset_y = 20

        # 1. Gambar Edges (Jalan)
        garis_tergambar = set()
        for u, neighbors in adj.items():
            if u not in nodes:
                continue
            x1 = nodes[u]["x"] * scale_x + offset_x
            y1 = nodes[u]["y"] * scale_y + offset_y

            for v, jarak, tipe_jalan in neighbors:
                if v not in nodes:
                    continue
                pair = tuple(sorted([u, v]))
                if pair in garis_tergambar:
                    continue
                garis_tergambar.add(pair)

                x2 = nodes[v]["x"] * scale_x + offset_x
                y2 = nodes[v]["y"] * scale_y + offset_y

                # Cek apakah bagian dari rute aktif Dijkstra
                is_active = False
                if self.active_path and len(self.active_path) > 1:
                    for i in range(len(self.active_path) - 1):
                        if (self.active_path[i] == u and self.active_path[i+1] == v) or \
                           (self.active_path[i] == v and self.active_path[i+1] == u):
                            is_active = True
                            break

                if is_active:
                    # Jalur aktif Dijkstra (Garis Hijau Tebal Bercahaya)
                    self.canvas.create_line(x1, y1, x2, y2, fill=theme.PRIMARY, width=6, capstyle=tk.ROUND, tags="rute_aktif")
                    self.canvas.create_line(x1, y1, x2, y2, fill="#a7f3d0", width=2, capstyle=tk.ROUND, tags="rute_aktif")
                else:
                    warna_jalur = "#cbd5e1" if tipe_jalan == "jalan_utama" else "#e2e8f0"
                    lebar = 3 if tipe_jalan == "jalan_utama" else 2
                    dash_style = (4, 4) if tipe_jalan == "pedestrian" else ()
                    self.canvas.create_line(x1, y1, x2, y2, fill=warna_jalur, width=lebar, dash=dash_style)

                # Label jarak di tengah garis
                mid_x = (x1 + x2) / 2
                mid_y = (y1 + y2) / 2
                self.canvas.create_text(mid_x, mid_y, text=f"{jarak} km", font=(theme.FONT_FAMILY, 7), fill="#94a3b8")

        # 2. Gambar Nodes (Gedung-gedung Kampus)
        for nama, data in nodes.items():
            cx = data["x"] * scale_x + offset_x
            cy = data["y"] * scale_y + offset_y
            r = 16

            is_asal = (nama == self.var_asal.get())
            is_tujuan = (nama == self.var_tujuan.get())
            in_path = nama in self.active_path

            if is_asal:
                warna_node = "#3b82f6"  # Blue
                outline_warna = "#1d4ed8"
            elif is_tujuan:
                warna_node = "#ef4444"  # Red
                outline_warna = "#b91c1c"
            elif in_path:
                warna_node = theme.PRIMARY
                outline_warna = theme.PRIMARY_DARK
            else:
                warna_node = "#ffffff"
                outline_warna = "#94a3b8"

            # Lingkaran Gedung
            self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r, fill=warna_node, outline=outline_warna, width=2)

            # Icon text simbol
            simbol = "A" if is_asal else ("T" if is_tujuan else "•")
            warna_simbol = "white" if (is_asal or is_tujuan or in_path) else theme.TEXT_DARK
            self.canvas.create_text(cx, cy, text=simbol, font=(theme.FONT_FAMILY, 9, "bold"), fill=warna_simbol)

            # Label Nama Gedung
            label_y = cy + r + 10
            self.canvas.create_text(cx, label_y, text=nama, font=(theme.FONT_FAMILY, 8, "bold"), fill=theme.TEXT_DARK)

    def update_rute_preview(self) -> None:
        """Menghitung rute Dijkstra dan mendemonstrasikan Polimorfisme Overloading."""
        asal = self.var_asal.get()
        tujuan = self.var_tujuan.get()

        armada_str = self.var_armada.get()
        armada_id = armada_str.split(" - ")[0].strip() if armada_str else None
        armada_obj = self.manager.cari_armada_by_id(armada_id) if armada_id else None
        tipe_armada = armada_obj.get_tipe_armada() if armada_obj else "Semua"

        # Hitung Dijkstra
        path, jarak_km = self.manager.graph.dijkstra_rute_terpendek(asal, tujuan, tipe_armada)
        self.active_path = path

        try:
            berat_val = float(self.ent_berat.get())
        except Exception:
            berat_val = 10.0

        # Demonstrasi Method Overloading: hitung_estimasi()
        if armada_id:
            # Overload 3 parameter: (jarak_km, berat_kg, armada_id)
            est = self.manager.hitung_estimasi(jarak_km, berat_val, armada_id)
        else:
            # Overload 2 parameter: (jarak_km, berat_kg)
            est = self.manager.hitung_estimasi(jarak_km, berat_val)

        self.lbl_estimasi_jarak.config(text=f"Jarak Rute Terpendek: {jarak_km:.2f} km")
        self.lbl_estimasi_biaya.config(text=f"Estimasi Biaya Operasional: Rp {est['biaya']:,.2f}")
        self.lbl_estimasi_emisi.config(text=f"Reduksi Emisi Bersih: {est['karbon_dihemat_kg']} kg CO2 (Hemat)")
        self.lbl_estimasi_tipe.config(text=f"Mode Overloading: {est['tipe_overload']}")

        rute_singkat = " ➔ ".join([p.split(" ")[0] for p in path])
        self.lbl_rute_info.config(text=f"Rute Optimal ({jarak_km} km): {rute_singkat}")

        self.gambar_peta_kampus()

    def _aksi_jalankan_dispatch(self) -> None:
        """Mengeksekusi proses pengiriman secara penuh."""
        try:
            pengirim = self.ent_pengirim.get().strip()
            asal = self.var_asal.get()
            tujuan = self.var_tujuan.get()
            kategori_raw = self.var_kategori.get()
            berat = float(self.ent_berat.get())
            tipe_layanan = self.var_tipe_layanan.get()

            armada_str = self.var_armada.get()
            if not armada_str:
                messagebox.showwarning("Peringatan", "Pilih armada terlebih dahulu.")
                return
            armada_id = armada_str.split(" - ")[0].strip()

            op_str = self.var_operator.get()
            if not op_str:
                messagebox.showwarning("Peringatan", "Pilih operator driver terlebih dahulu.")
                return
            operator_id = op_str.split(" - ")[0].strip()

            if asal == tujuan:
                messagebox.showwarning("Validasi", "Gedung asal dan tujuan tidak boleh sama.")
                return

            # Buat instance objek layanan berbasis polimorfisme Inheritance
            id_layanan = f"REQ-{len(self.manager.daftar_layanan) + 101}"
            if "Express" in tipe_layanan:
                layanan = PermintaanExpress(id_layanan, pengirim, asal, tujuan, berat, "Muatan Express Cepat", kategori_raw, garansi_menit=20)
            elif "B3" in tipe_layanan:
                layanan = PermintaanKhususB3(id_layanan, pengirim, asal, tujuan, berat, "Muatan E-Waste / B3", kategori_raw, tingkat_bahaya="Tinggi")
            else:
                layanan = PermintaanReguler(id_layanan, pengirim, asal, tujuan, berat, "Muatan Reguler", kategori_raw)

            self.manager.tambah_layanan(layanan)

            # Eksekusi dispatch melalui controller
            hasil = self.manager.jalankan_dispatch(id_layanan, armada_id, operator_id)

            messagebox.showinfo(
                "Dispatch Sukses!",
                f"✅ Pengiriman Berhasil Dijalankan!\n\n"
                f"ID Layanan: {hasil['layanan_id']}\n"
                f"Armada: {hasil['armada_id']} | Driver: {hasil['operator']}\n"
                f"Total Jarak: {hasil['jarak_km']} km\n"
                f"Biaya Layanan: Rp {hasil['biaya_layanan']:,.2f}\n"
                f"Reduksi Jejak Karbon: {hasil['karbon_dihemat_kg']} kg CO2\n\n"
                f"SOP: {hasil['instruksi']}"
            )

            # Jalankan simulasi animasi pergerakan
            self._mulai_animasi_pergerakan()

        except ValueError as ve:
            messagebox.showerror("Validasi Error", str(ve))
        except Exception as e:
            messagebox.showerror("Error Dispatch", f"Gagal mengeksekusi dispatch:\n{str(e)}")

    def _mulai_animasi_pergerakan(self) -> None:
        """Menampilkan animasi armada bergerak di peta dari titik awal ke tujuan."""
        if not self.active_path or len(self.active_path) < 2:
            messagebox.showinfo("Animasi", "Tentukan rute asal dan tujuan yang valid terlebih dahulu.")
            return

        nodes = self.manager.graph.nodes
        scale_x = 1.15
        scale_y = 1.05
        offset_x = 30
        offset_y = 20

        # Koordinat titik-titik rute
        titik_koordinat = []
        for gedung in self.active_path:
            if gedung in nodes:
                x = nodes[gedung]["x"] * scale_x + offset_x
                y = nodes[gedung]["y"] * scale_y + offset_y
                titik_koordinat.append((x, y))

        if len(titik_koordinat) < 2:
            return

        self.canvas.delete("kendaraan_animasi")

        # Buat marker kendaraan
        x0, y0 = titik_koordinat[0]
        marker = self.canvas.create_oval(x0 - 9, y0 - 9, x0 + 9, y0 + 9, fill="#f59e0b", outline="#b45309", width=2, tags="kendaraan_animasi")
        label_v = self.canvas.create_text(x0, y0 - 15, text="🚚 Armada", font=(theme.FONT_FAMILY, 8, "bold"), fill="#d97706", tags="kendaraan_animasi")

        def animasikan(segmen_idx, step_progress):
            if segmen_idx >= len(titik_koordinat) - 1:
                # Selesai animasi
                self.canvas.delete("kendaraan_animasi")
                return

            p1 = titik_koordinat[segmen_idx]
            p2 = titik_koordinat[segmen_idx + 1]

            cur_x = p1[0] + (p2[0] - p1[0]) * (step_progress / 10.0)
            cur_y = p1[1] + (p2[1] - p1[1]) * (step_progress / 10.0)

            self.canvas.coords(marker, cur_x - 9, cur_y - 9, cur_x + 9, cur_y + 9)
            self.canvas.coords(label_v, cur_x, cur_y - 15)

            if step_progress < 10:
                self.after(35, animasikan, segmen_idx, step_progress + 1)
            else:
                self.after(35, animasikan, segmen_idx + 1, 0)

        animasikan(0, 0)

