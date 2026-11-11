# ==============================================================================
# File: gui/main_window.py
# Deskripsi: Jendela Aplikasi Desktop Utama Dapur Manis Enterprise (Tkinter).
# ==============================================================================

import tkinter as tk
from tkinter import messagebox
from typing import Dict

from services.bakery_manager import BakeryManager
from gui import theme
from gui.pos_view import PosView
from gui.pesanan_view import PesananView
from gui.delivery_view import DeliveryView
from gui.inventory_view import InventoryView
from gui.finance_view import FinanceView


class MainWindow(tk.Tk):
    """
    Kelas Jendela Utama Desktop GUI Sistem Informasi Dapur Manis Enterprise.
    """

    def __init__(self):
        super().__init__()

        self.title("Dapur Manis Enterprise - Bakery Management & Smart POS System (OOP Edition)")
        self.geometry("1180x720")
        self.minsize(1050, 650)

        # Inisialisasi Controller Bisnis
        self.manager = BakeryManager()

        # Styling
        theme.terapkan_style(self)

        self._bangun_struktur()
        self.ganti_tab("pos")

    def _bangun_struktur(self) -> None:
        # ======================================================================
        # SIDEBAR (KIRI) - Dark Espresso Burgundy
        # ======================================================================
        self.sidebar = tk.Frame(self, bg=theme.BG_SIDEBAR, width=240)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y)
        self.sidebar.pack_propagate(False)

        # Brand Header
        brand_box = tk.Frame(self.sidebar, bg=theme.BG_SIDEBAR, padx=16, pady=20)
        brand_box.pack(fill=tk.X)

        tk.Label(
            brand_box,
            text="🥐 Dapur Manis",
            font=(theme.FONT_FAMILY, 15, "bold"),
            bg=theme.BG_SIDEBAR,
            fg=theme.ACCENT_GOLD
        ).pack(anchor="w")

        tk.Label(
            brand_box,
            text="BAKERY & PATISSERIE",
            font=(theme.FONT_FAMILY, 7, "bold"),
            bg=theme.BG_SIDEBAR,
            fg="#f3d8a8"
        ).pack(anchor="w", pady=(2, 0))

        tk.Frame(self.sidebar, bg="#432227", height=1).pack(fill=tk.X, padx=12, pady=10)

        # Navigasi Menu
        nav_box = tk.Frame(self.sidebar, bg=theme.BG_SIDEBAR, padx=10)
        nav_box.pack(fill=tk.X)

        self.nav_buttons: Dict[str, tk.Button] = {}

        daftar_menu = [
            ("pos", "🥐 Kasir POS & Katalog"),
            ("pesanan", "👩‍🍳 Antrean Dapur & Order"),
            ("delivery", "🛵 Rute Kurir (Dijkstra)"),
            ("inventory", "📦 Stok & Resep (Tree)"),
            ("finance", "📈 Keuangan & Ekspor")
        ]

        for tab_id, label in daftar_menu:
            btn = tk.Button(
                nav_box,
                text=label,
                font=(theme.FONT_FAMILY, 9),
                bg=theme.BG_SIDEBAR,
                fg="#eed5c6",
                activebackground=theme.PRIMARY,
                activeforeground="white",
                relief="flat",
                anchor="w",
                padx=14,
                pady=10,
                command=lambda t=tab_id: self.ganti_tab(t)
            )
            btn.pack(fill=tk.X, pady=2)
            self.nav_buttons[tab_id] = btn

        # Info Kelompok Mahasiswa
        bottom_box = tk.Frame(self.sidebar, bg="#1a0c0e", padx=14, pady=12)
        bottom_box.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=10)

        tk.Label(
            bottom_box,
            text="KELOMPOK PBO - 2025/2026",
            font=(theme.FONT_FAMILY, 7, "bold"),
            bg="#1a0c0e",
            fg=theme.ACCENT_GOLD
        ).pack(anchor="w")

        tk.Label(
            bottom_box,
            text="D4 MANAJEMEN INFORMATIKA",
            font=(theme.FONT_FAMILY, 7),
            bg="#1a0c0e",
            fg="#a88e84"
        ).pack(anchor="w", pady=(0, 4))

        anggota = [
            ("Dilla Angelina Damiri", "25091397095"),
            ("Rafael Maulana", "25091397111"),
            ("Andrasena Nugraha", "25091397129")
        ]

        for n, nim in anggota:
            tk.Label(
                bottom_box,
                text=f"• {n}",
                font=(theme.FONT_FAMILY, 7, "bold"),
                bg="#1a0c0e",
                fg="#fbeae8"
            ).pack(anchor="w")
            tk.Label(
                bottom_box,
                text=f"  NIM: {nim}",
                font=(theme.FONT_FAMILY, 7),
                bg="#1a0c0e",
                fg="#a88e84"
            ).pack(anchor="w", pady=(0, 2))

        # ======================================================================
        # CONTENT AREA (KANAN)
        # ======================================================================
        self.content_area = tk.Frame(self, bg=theme.BG_MAIN)
        self.content_area.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.views = {
            "pos": PosView(self.content_area, self.manager, on_pesanan_selesai_callback=self._on_pesanan_bertambah),
            "pesanan": PesananView(self.content_area, self.manager),
            "delivery": DeliveryView(self.content_area, self.manager),
            "inventory": InventoryView(self.content_area, self.manager),
            "finance": FinanceView(self.content_area, self.manager)
        }

    def _on_pesanan_bertambah(self) -> None:
        if "pesanan" in self.views:
            self.views["pesanan"].perbarui_tabel_pesanan()
        if "finance" in self.views:
            self.views["finance"].perbarui_kpi()

    def ganti_tab(self, tab_id: str) -> None:
        if tab_id not in self.views:
            return

        for v in self.views.values():
            v.pack_forget()

        for t, btn in self.nav_buttons.items():
            if t == tab_id:
                btn.config(bg=theme.PRIMARY, fg="white", font=(theme.FONT_FAMILY, 9, "bold"))
            else:
                btn.config(bg=theme.BG_SIDEBAR, fg="#eed5c6", font=(theme.FONT_FAMILY, 9))

        view = self.views[tab_id]
        view.pack(fill=tk.BOTH, expand=True)

        if hasattr(view, "perbarui_tabel_pesanan"):
            view.perbarui_tabel_pesanan()
        elif hasattr(view, "perbarui_tabel_stok"):
            view.perbarui_tabel_stok()
        elif hasattr(view, "perbarui_kpi"):
            view.perbarui_kpi()
        elif hasattr(view, "perbarui_katalog_tabel"):
            view.perbarui_katalog_tabel()

