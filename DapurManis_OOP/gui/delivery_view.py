# ==============================================================================
# File: gui/delivery_view.py
# Deskripsi: Tampilan Peta Rute Pengiriman Kurir Dapur Manis (Algoritma Dijkstra
# + Haversine Stored Function BDL `fn_hitung_jarak_km` & `fn_hitung_ongkir`).
# ==============================================================================

import tkinter as tk
from tkinter import ttk
from typing import List

from services.bakery_manager import BakeryManager
from gui import theme


class DeliveryView(tk.Frame):
    """
    Panel Antarmuka Rute Pengiriman Kurir & Visualisasi Algoritma Dijkstra + Haversine.
    """

    def __init__(self, parent: tk.Widget, manager: BakeryManager):
        super().__init__(parent, bg=theme.BG_MAIN)
        self.manager = manager
        self.active_path: List[str] = []

        self._bangun_tampilan()
        self.gambar_peta_surabaya()

    def _bangun_tampilan(self) -> None:
        top_bar = tk.Frame(self, bg=theme.BG_CARD, padx=20, pady=12, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        top_bar.pack(fill=tk.X, padx=15, pady=(15, 10))

        tk.Label(
            top_bar,
            text="🛵 Rute Kurir, Haversine & Ongkir Otomatis (fn_hitung_ongkir)",
            font=(theme.FONT_FAMILY, 13, "bold"),
            bg=theme.BG_CARD,
            fg=theme.PRIMARY
        ).pack(anchor="w")

        toko = self.manager.toko_config
        tk.Label(
            top_bar,
            text=f"Titik Pusat: {toko.get('nama_toko')} ({toko.get('latitude')}, {toko.get('longitude')}) | Ongkir Dasar: Rp {toko.get('ongkir_dasar', 5000):,.0f} (<= {toko.get('jarak_dasar_km', 2)} km) + Rp {toko.get('tarif_per_km', 2500):,.0f}/km",
            font=(theme.FONT_FAMILY, 8),
            bg=theme.BG_CARD,
            fg=theme.TEXT_MUTED
        ).pack(anchor="w", pady=(2, 0))

        split = tk.Frame(self, bg=theme.BG_MAIN)
        split.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

        left_box = tk.Frame(split, bg=theme.BG_CARD, width=340, highlightthickness=1,
                            highlightbackground=theme.BORDER_COLOR, padx=14, pady=12)
        left_box.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left_box.pack_propagate(False)

        tk.Label(left_box, text="Simulasi Antar Pesanan", font=(theme.FONT_FAMILY, 10, "bold"),
                 bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(anchor="w", pady=(0, 8))

        form_rute = tk.Frame(left_box, bg=theme.BG_CARD)
        form_rute.pack(fill=tk.X)

        tk.Label(form_rute, text="Titik Asal Toko:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=0, column=0, sticky="w", pady=3)
        self.var_asal = tk.StringVar(value="Toko Dapur Manis (Ketintang)")
        cb_asal = ttk.Combobox(form_rute, textvariable=self.var_asal, values=self.manager.graph.get_daftar_lokasi(), state="readonly")
        cb_asal.grid(row=0, column=1, sticky="ew", pady=3)
        cb_asal.bind("<<ComboboxSelected>>", lambda e: self._kalkulasi_rute())

        tk.Label(form_rute, text="Lokasi Pembeli:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=1, column=0, sticky="w", pady=3)
        self.var_tujuan = tk.StringVar(value="Royal Plaza Surabaya")
        cb_tujuan = ttk.Combobox(form_rute, textvariable=self.var_tujuan, values=self.manager.graph.get_daftar_lokasi(), state="readonly")
        cb_tujuan.grid(row=1, column=1, sticky="ew", pady=3)
        cb_tujuan.bind("<<ComboboxSelected>>", lambda e: self._kalkulasi_rute())

        form_rute.columnconfigure(1, weight=1)

        res_box = tk.LabelFrame(left_box, text="Kalkulasi Rute Dijkstra & Stored Function BDL", font=(theme.FONT_FAMILY, 8, "bold"),
                                bg=theme.BG_CARD, fg=theme.PRIMARY, padx=10, pady=8)
        res_box.pack(fill=tk.X, pady=12)

        self.lbl_jarak = tk.Label(res_box, text="Jarak Rute Dijkstra: - km", font=(theme.FONT_FAMILY, 8), bg=theme.BG_CARD, fg=theme.TEXT_DARK)
        self.lbl_jarak.pack(anchor="w")

        self.lbl_haversine = tk.Label(res_box, text="Jarak Lurus Haversine: - km", font=(theme.FONT_FAMILY, 8), bg=theme.BG_CARD, fg=theme.TEXT_MUTED)
        self.lbl_haversine.pack(anchor="w")

        self.lbl_waktu = tk.Label(res_box, text="Estimasi Waktu: - menit", font=(theme.FONT_FAMILY, 8), bg=theme.BG_CARD, fg=theme.TEXT_DARK)
        self.lbl_waktu.pack(anchor="w")

        self.lbl_ongkir = tk.Label(res_box, text="Tarif Ongkir (fn_hitung_ongkir): Rp -", font=(theme.FONT_FAMILY, 9, "bold"), bg=theme.BG_CARD, fg=theme.PRIMARY)
        self.lbl_ongkir.pack(anchor="w", pady=(4, 0))

        btn_anim = tk.Button(
            left_box, text="🛵 Simulasikan Motor Kurir", bg=theme.PRIMARY, fg="white",
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=10, pady=8,
            command=self._mulai_animasi_kurir
        )
        btn_anim.pack(fill=tk.X, pady=(10, 4))

        right_box = tk.Frame(split, bg=theme.BG_CARD, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        right_box.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(right_box, bg="#fffaf5", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self._kalkulasi_rute()

    def gambar_peta_surabaya(self) -> None:
        self.canvas.delete("all")
        nodes = self.manager.graph.nodes
        adj = self.manager.graph.adj_list

        scale_x = 1.2
        scale_y = 1.05
        ox = 35
        oy = 20

        garis_tergambar = set()
        for u, neighbors in adj.items():
            if u not in nodes:
                continue
            x1 = nodes[u]["x"] * scale_x + ox
            y1 = nodes[u]["y"] * scale_y + oy

            for v, dist in neighbors:
                if v not in nodes:
                    continue
                pair = tuple(sorted([u, v]))
                if pair in garis_tergambar:
                    continue
                garis_tergambar.add(pair)

                x2 = nodes[v]["x"] * scale_x + ox
                y2 = nodes[v]["y"] * scale_y + oy

                is_active = False
                if self.active_path and len(self.active_path) > 1:
                    for i in range(len(self.active_path) - 1):
                        if (self.active_path[i] == u and self.active_path[i+1] == v) or \
                           (self.active_path[i] == v and self.active_path[i+1] == u):
                            is_active = True
                            break

                if is_active:
                    self.canvas.create_line(x1, y1, x2, y2, fill=theme.PRIMARY, width=5, capstyle=tk.ROUND)
                    self.canvas.create_line(x1, y1, x2, y2, fill=theme.ACCENT_GOLD, width=2, capstyle=tk.ROUND)
                else:
                    self.canvas.create_line(x1, y1, x2, y2, fill="#ebdcd0", width=2)

                self.canvas.create_text((x1 + x2)/2, (y1 + y2)/2, text=f"{dist} km", font=(theme.FONT_FAMILY, 7), fill="#a89083")

        for nama, data in nodes.items():
            cx = data["x"] * scale_x + ox
            cy = data["y"] * scale_y + oy
            r = 14

            is_toko = ("Toko" in nama)
            is_asal = (nama == self.var_asal.get())
            is_tujuan = (nama == self.var_tujuan.get())
            in_path = (nama in self.active_path)

            if is_toko or is_asal:
                bg_c = theme.PRIMARY
                ol_c = theme.PRIMARY_DARK
                sym = "🏠"
            elif is_tujuan:
                bg_c = "#e11d48"
                ol_c = "#9f1239"
                sym = "📍"
            elif in_path:
                bg_c = theme.ACCENT_BROWN
                ol_c = "#451a03"
                sym = "•"
            else:
                bg_c = "#ffffff"
                ol_c = "#d6c2b4"
                sym = "•"

            self.canvas.create_oval(cx - r, cy - r, cx + r, cy + r, fill=bg_c, outline=ol_c, width=2)
            self.canvas.create_text(cx, cy, text=sym, font=(theme.FONT_FAMILY, 8, "bold"), fill="white" if (in_path or is_asal or is_tujuan) else theme.TEXT_DARK)
            self.canvas.create_text(cx, cy + r + 10, text=nama, font=(theme.FONT_FAMILY, 7, "bold"), fill=theme.TEXT_DARK)

    def _kalkulasi_rute(self) -> None:
        asal = self.var_asal.get()
        tujuan = self.var_tujuan.get()

        path, jarak_km, menit, ongkir = self.manager.graph.dijkstra_rute_terdekat(asal, tujuan)
        self.active_path = path

        n1 = self.manager.graph.nodes.get(asal, {})
        n2 = self.manager.graph.nodes.get(tujuan, {})
        jarak_hav = 0.0
        if "lat" in n1 and "lat" in n2:
            jarak_hav = self.manager.graph.hitung_jarak_haversine(n1["lat"], n1["lng"], n2["lat"], n2["lng"])

        self.lbl_jarak.config(text=f"Jarak Rute Dijkstra: {jarak_km:.2f} km")
        self.lbl_haversine.config(text=f"Jarak Lurus Haversine: {jarak_hav:.2f} km")
        self.lbl_waktu.config(text=f"Estimasi Waktu: {menit} menit")
        self.lbl_ongkir.config(text=f"Tarif Ongkir: Rp {ongkir:,.0f}")

        self.gambar_peta_surabaya()

    def _mulai_animasi_kurir(self) -> None:
        if not self.active_path or len(self.active_path) < 2:
            return

        nodes = self.manager.graph.nodes
        scale_x = 1.2
        scale_y = 1.05
        ox = 35
        oy = 20

        coords = []
        for g in self.active_path:
            if g in nodes:
                coords.append((nodes[g]["x"] * scale_x + ox, nodes[g]["y"] * scale_y + oy))

        if len(coords) < 2:
            return

        self.canvas.delete("kurir_marker")
        x0, y0 = coords[0]
        marker = self.canvas.create_oval(x0 - 8, y0 - 8, x0 + 8, y0 + 8, fill=theme.ACCENT_GOLD, outline="#92400e", width=2, tags="kurir_marker")
        label_k = self.canvas.create_text(x0, y0 - 14, text="🛵 Kurir", font=(theme.FONT_FAMILY, 7, "bold"), fill=theme.PRIMARY, tags="kurir_marker")

        def langkah(seg, step):
            if seg >= len(coords) - 1:
                self.canvas.delete("kurir_marker")
                return

            p1 = coords[seg]
            p2 = coords[seg + 1]

            cx = p1[0] + (p2[0] - p1[0]) * (step / 10.0)
            cy = p1[1] + (p2[1] - p1[1]) * (step / 10.0)

            self.canvas.coords(marker, cx - 8, cy - 8, cx + 8, cy + 8)
            self.canvas.coords(label_k, cx, cy - 14)

            if step < 10:
                self.after(35, langkah, seg, step + 1)
            else:
                self.after(35, langkah, seg + 1, 0)

        langkah(0, 0)
