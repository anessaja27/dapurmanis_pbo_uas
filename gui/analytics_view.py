# ==============================================================================
# File: gui/analytics_view.py
# Deskripsi: Tampilan Analitik Hijau, Leaderboard Operator, dan Visualisasi Tree.
# Mengimplementasikan struktur data Tree, visual chart kanvas, dan gamifikasi.
# ==============================================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import List

from services.logistics_manager import LogisticsManager
from gui import theme


class AnalyticsView(tk.Frame):
    """
    Panel Antarmuka Analitik Keberlanjutan, Leaderboard Operator, dan Taksonomi Tree.
    """

    def __init__(self, parent: tk.Widget, manager: LogisticsManager):
        super().__init__(parent, bg=theme.BG_MAIN)
        self.manager = manager

        self._bangun_tampilan()
        self.perbarui_leaderboard()
        self.gambar_chart_emisi()

    def _bangun_tampilan(self) -> None:
        # Header View
        header_frame = tk.Frame(self, bg=theme.BG_CARD, padx=20, pady=14, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        header_frame.pack(fill=tk.X, padx=20, pady=(15, 12))

        tk.Label(
            header_frame,
            text="📈 Analitik Lingkungan, Leaderboard & Struktur Tree",
            font=(theme.FONT_FAMILY, 14, "bold"),
            bg=theme.BG_CARD,
            fg=theme.TEXT_DARK
        ).pack(anchor="w")

        tk.Label(
            header_frame,
            text="Visualisasi Efisiensi Karbon, Peringkat Driver Mahasiswa Ramah Lingkungan, dan Hierarki Tree Limbah Daur Ulang",
            font=(theme.FONT_FAMILY, 9),
            bg=theme.BG_CARD,
            fg=theme.TEXT_MUTED
        ).pack(anchor="w", pady=(2, 0))

        # Kontainer 2 Kolom (Kiri: Leaderboard & Chart Emisi, Kanan: Tree Taksonomi)
        split_frame = tk.Frame(self, bg=theme.BG_MAIN)
        split_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 15))

        # ======================================================================
        # KOLOM KIRI: LEADERBOARD & GRAFIK EMISI
        # ======================================================================
        left_col = tk.Frame(split_frame, bg=theme.BG_MAIN, width=460)
        left_col.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # 1. Leaderboard Box
        lb_box = tk.Frame(left_col, bg=theme.BG_CARD, padx=12, pady=10, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        lb_box.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

        tk.Label(lb_box, text="🏆 Leaderboard Driver Terhijau (Eco-Ranking)", font=(theme.FONT_FAMILY, 10, "bold"),
                 bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(anchor="w", pady=(0, 6))

        kolom_lb = ("rank", "nama", "nim", "rating", "trip", "karbon")
        self.tree_lb = ttk.Treeview(lb_box, columns=kolom_lb, show="headings", height=5)
        self.tree_lb.heading("rank", text="Pos")
        self.tree_lb.heading("nama", text="Nama Driver")
        self.tree_lb.heading("nim", text="NIM / NIP")
        self.tree_lb.heading("rating", text="Rating")
        self.tree_lb.heading("trip", text="Trip")
        self.tree_lb.heading("karbon", text="Hemat CO2 (kg)")

        self.tree_lb.column("rank", width=40, anchor="center")
        self.tree_lb.column("nama", width=140, anchor="w")
        self.tree_lb.column("nim", width=95, anchor="center")
        self.tree_lb.column("rating", width=65, anchor="center")
        self.tree_lb.column("trip", width=50, anchor="center")
        self.tree_lb.column("karbon", width=95, anchor="center")

        self.tree_lb.pack(fill=tk.BOTH, expand=True)

        # 2. Grafik Kanvas Batang Reduksi Emisi
        chart_box = tk.Frame(left_col, bg=theme.BG_CARD, padx=12, pady=10, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        chart_box.pack(fill=tk.BOTH, expand=True)

        tk.Label(chart_box, text="📊 Perbandingan Emisi Karbon vs Penghematan (kg CO2)", font=(theme.FONT_FAMILY, 10, "bold"),
                 bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(anchor="w", pady=(0, 4))

        self.chart_canvas = tk.Canvas(chart_box, bg="#f8fafc", height=140, highlightthickness=0)
        self.chart_canvas.pack(fill=tk.BOTH, expand=True)

        # ======================================================================
        # KOLOM KANAN: STRUKTUR DATA TREE (TAKSONOMI SUMBER DAYA)
        # ======================================================================
        right_col = tk.Frame(split_frame, bg=theme.BG_CARD, width=420, padx=14, pady=10,
                             highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        right_col.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        tk.Label(right_col, text="🌳 Struktur Data Tree: Taksonomi Daur Ulang Kampus", font=(theme.FONT_FAMILY, 10, "bold"),
                 bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(anchor="w", pady=(0, 4))

        tk.Label(right_col, text="Penerapan struktur Tree (Pre-Order Traversal & Hierarki Subkategori)",
                 font=(theme.FONT_FAMILY, 8), bg=theme.BG_CARD, fg=theme.TEXT_MUTED).pack(anchor="w", pady=(0, 6))

        # Text area untuk menampilkan struktur tree secara visual
        tree_text_frame = tk.Frame(right_col, bg=theme.BG_CARD)
        tree_text_frame.pack(fill=tk.BOTH, expand=True)

        self.txt_tree = tk.Text(tree_text_frame, bg="#f8fafc", fg=theme.TEXT_DARK, font=("Consolas", 8),
                                wrap=tk.NONE, relief="flat", padx=8, pady=8)
        sb_y = ttk.Scrollbar(tree_text_frame, orient=tk.VERTICAL, command=self.txt_tree.yview)
        sb_x = ttk.Scrollbar(tree_text_frame, orient=tk.HORIZONTAL, command=self.txt_tree.xview)
        self.txt_tree.configure(yscrollcommand=sb_y.set, xscrollcommand=sb_x.set)

        self.txt_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sb_y.pack(side=tk.RIGHT, fill=tk.Y)
        sb_x.pack(side=tk.BOTTOM, fill=tk.X)

        self._tampilkan_isi_tree()

    def perbarui_leaderboard(self) -> None:
        """Mengurutkan dan memperbarui tabel peringkat driver."""
        for row in self.tree_lb.get_children():
            self.tree_lb.delete(row)

        # Urutkan berdasarkan karbon dihemat descending
        sorted_ops = sorted(self.manager.daftar_operator, key=lambda x: (x.karbon_dihemat_kg, x.rating_hijau), reverse=True)

        medali = ["🥇", "🥈", "🥉", "4", "5", "6"]
        for idx, op in enumerate(sorted_ops):
            pos = medali[idx] if idx < len(medali) else str(idx + 1)
            self.tree_lb.insert("", tk.END, values=(
                pos,
                op.nama,
                op._nim_nip,
                f"⭐ {op.rating_hijau:.1f}",
                op.total_trip,
                f"{op.karbon_dihemat_kg:.2f}"
            ))

    def _tampilkan_isi_tree(self) -> None:
        """Mengambil data traversal Pre-Order dari KategoriLimbahTree."""
        lines = self.manager.tree_kategori.root.traverse_preorder()
        self.txt_tree.delete("1.0", tk.END)
        self.txt_tree.insert(tk.END, "\n".join(lines))
        self.txt_tree.config(state=tk.DISABLED)

    def gambar_chart_emisi(self) -> None:
        """Menggambar diagram batang komparasi reduksi emisi di kanvas Tkinter."""
        self.chart_canvas.delete("all")

        # Ambil data emisi armada
        data_kategori = [
            ("Van Listrik (EV)", 0.025, 0.240, theme.PRIMARY),
            ("Sepeda Kargo", 0.000, 0.265, theme.ACCENT_BLUE),
            ("Truk B35", 0.165, 0.100, theme.ACCENT_ORANGE)
        ]

        w = 420
        h = 130
        x_start = 30
        y_bottom = 100
        bar_width = 30
        gap = 120

        # Sumbu horizontal
        self.chart_canvas.create_line(x_start - 10, y_bottom, w - 20, y_bottom, fill="#cbd5e1", width=1)

        for i, (label, emisi_dihasilkan, emisi_dihemat, warna) in enumerate(data_kategori):
            bx = x_start + (i * gap)

            # Batang 1: Emisi Dihasilkan (merah/abu)
            h_emisi = int(emisi_dihasilkan * 280)
            self.chart_canvas.create_rectangle(bx, y_bottom - h_emisi, bx + bar_width, y_bottom, fill="#f87171", outline="")
            self.chart_canvas.create_text(bx + bar_width/2, y_bottom - h_emisi - 7, text=f"{emisi_dihasilkan:.3f}", font=(theme.FONT_FAMILY, 7), fill="#ef4444")

            # Batang 2: Emisi Dihemat (hijau/biru/warna)
            h_hemat = int(emisi_dihemat * 280)
            self.chart_canvas.create_rectangle(bx + bar_width + 4, y_bottom - h_hemat, bx + (bar_width*2) + 4, y_bottom, fill=warna, outline="")
            self.chart_canvas.create_text(bx + bar_width*1.5 + 4, y_bottom - h_hemat - 7, text=f"{emisi_dihemat:.3f}", font=(theme.FONT_FAMILY, 7), fill=warna)

            # Label bawah
            self.chart_canvas.create_text(bx + bar_width, y_bottom + 15, text=label, font=(theme.FONT_FAMILY, 7, "bold"), fill=theme.TEXT_DARK)

        # Legend kecil
        self.chart_canvas.create_rectangle(w - 140, 10, w - 130, 20, fill="#f87171", outline="")
        self.chart_canvas.create_text(w - 85, 15, text="Emisi Keluar (kg)", font=(theme.FONT_FAMILY, 7), fill=theme.TEXT_MUTED)

        self.chart_canvas.create_rectangle(w - 140, 25, w - 130, 35, fill=theme.PRIMARY, outline="")
        self.chart_canvas.create_text(w - 85, 30, text="Emisi Dihemat (kg)", font=(theme.FONT_FAMILY, 7), fill=theme.TEXT_MUTED)

