# ==============================================================================
# File: gui/main_window.py
# Deskripsi: Jendela Aplikasi Utama dengan Sidebar Navigasi Modern Multi-Tab.
# Menampilkan identitas mahasiswa kelompok dan mengoordinasikan seluruh tampilan.
# ==============================================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict

from services.logistics_manager import LogisticsManager
from gui import theme
from gui.dashboard_view import DashboardView
from gui.armada_view import ArmadaView
from gui.dispatch_view import DispatchView
from gui.analytics_view import AnalyticsView


class MainWindow(tk.Tk):
    """
    Kelas Jendela Utama GUI Aplikasi EcoLogix UNESA.
    """

    def __init__(self):
        super().__init__()

        self.title("EcoLogix UNESA - Sistem Manajemen Logistik & Daur Ulang Kampus Ramah Lingkungan")
        self.geometry("1180x720")
        self.minsize(1050, 650)

        # Inisialisasi Service Manager (OOP Controller)
        self.manager = LogisticsManager()

        # Terapkan Tema Desain
        theme.terapkan_style(self)

        self._bangun_struktur_layout()
        self.ganti_tab("dashboard")

    def _bangun_struktur_layout(self) -> None:
        """Membangun layout 2 panel: Sidebar navigasi di kiri, Konten di kanan."""
        # ======================================================================
        # SIDEBAR NAVIGASI (KIRI)
        # ======================================================================
        self.sidebar = tk.Frame(self, bg=theme.BG_SIDEBAR, width=240)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y)
        self.sidebar.pack_propagate(False)

        # 1. Branding Header
        brand_frame = tk.Frame(self.sidebar, bg=theme.BG_SIDEBAR, padx=16, pady=20)
        brand_frame.pack(fill=tk.X)

        tk.Label(
            brand_frame,
            text="🌿 EcoLogix",
            font=(theme.FONT_FAMILY, 16, "bold"),
            bg=theme.BG_SIDEBAR,
            fg=theme.PRIMARY_HOVER
        ).pack(anchor="w")

        tk.Label(
            brand_frame,
            text="UNESA GREEN CAMPUS",
            font=(theme.FONT_FAMILY, 8, "bold"),
            bg=theme.BG_SIDEBAR,
            fg="#94a3b8"
        ).pack(anchor="w", pady=(2, 0))

        # Garis Pembatas
        tk.Frame(self.sidebar, bg="#1e293b", height=1).pack(fill=tk.X, padx=12, pady=10)

        # 2. Tombol Navigasi
        nav_frame = tk.Frame(self.sidebar, bg=theme.BG_SIDEBAR, padx=10)
        nav_frame.pack(fill=tk.X)

        self.nav_buttons: Dict[str, tk.Button] = {}

        daftar_menu = [
            ("dashboard", "📊 Dashboard Utama"),
            ("armada", "🚚 Manajemen Armada"),
            ("dispatch", "🗺️ Dispatch & Peta Graf"),
            ("analitik", "📈 Analitik & Leaderboard")
        ]

        for tab_id, teks in daftar_menu:
            btn = tk.Button(
                nav_frame,
                text=teks,
                font=(theme.FONT_FAMILY, 9),
                bg=theme.BG_SIDEBAR,
                fg="#cbd5e1",
                activebackground=theme.BG_SIDEBAR_ACTIVE,
                activeforeground="white",
                relief="flat",
                anchor="w",
                padx=14,
                pady=10,
                command=lambda t=tab_id: self.ganti_tab(t)
            )
            btn.pack(fill=tk.X, pady=2)
            self.nav_buttons[tab_id] = btn

        # 3. Bagian Bawah Sidebar: Profil Anggota Kelompok Mahasiswa
        bottom_box = tk.Frame(self.sidebar, bg="#0b1120", padx=14, pady=14)
        bottom_box.pack(side=tk.BOTTOM, fill=tk.X, padx=10, pady=10)

        tk.Label(
            bottom_box,
            text="KELOMPOK PBO - 2025/2026",
            font=(theme.FONT_FAMILY, 7, "bold"),
            bg="#0b1120",
            fg="#38bdf8"
        ).pack(anchor="w")

        tk.Label(
            bottom_box,
            text="D4 MANAJEMEN INFORMATIKA",
            font=(theme.FONT_FAMILY, 7),
            bg="#0b1120",
            fg="#94a3b8"
        ).pack(anchor="w", pady=(0, 6))

        anggota = [
            ("Dilla Angelina Damiri", "25091397095"),
            ("Rafael Maulana", "25091397111"),
            ("Andrasena Nugraha", "25091397129")
        ]

        for nama, nim in anggota:
            tk.Label(
                bottom_box,
                text=f"• {nama}",
                font=(theme.FONT_FAMILY, 8, "bold"),
                bg="#0b1120",
                fg="#e2e8f0"
            ).pack(anchor="w")
            tk.Label(
                bottom_box,
                text=f"  NIM: {nim}",
                font=(theme.FONT_FAMILY, 7),
                bg="#0b1120",
                fg="#64748b"
            ).pack(anchor="w", pady=(0, 3))

        # ======================================================================
        # CONTENT CONTAINER (KANAN)
        # ======================================================================
        self.content_area = tk.Frame(self, bg=theme.BG_MAIN)
        self.content_area.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # Inisialisasi Tampilan Views
        self.views: Dict[str, tk.Frame] = {
            "dashboard": DashboardView(self.content_area, self.manager, self.ganti_tab),
            "armada": ArmadaView(self.content_area, self.manager),
            "dispatch": DispatchView(self.content_area, self.manager),
            "analitik": AnalyticsView(self.content_area, self.manager)
        }

    def ganti_tab(self, tab_id: str) -> None:
        """Mengalihkan tampilan antar-tab di content area."""
        if tab_id not in self.views:
            return

        # Sembunyikan semua view
        for v in self.views.values():
            v.pack_forget()

        # Update styling tombol aktif
        for t_id, btn in self.nav_buttons.items():
            if t_id == tab_id:
                btn.config(bg=theme.PRIMARY, fg="white", font=(theme.FONT_FAMILY, 9, "bold"))
            else:
                btn.config(bg=theme.BG_SIDEBAR, fg="#cbd5e1", font=(theme.FONT_FAMILY, 9))

        # Tampilkan view yang dipilih
        target_view = self.views[tab_id]
        target_view.pack(fill=tk.BOTH, expand=True)

        # Refresh data jika view mendukung
        if hasattr(target_view, "perbarui_data"):
            target_view.perbarui_data()
        elif hasattr(target_view, "perbarui_tabel"):
            target_view.perbarui_tabel()
        elif hasattr(target_view, "perbarui_dropdown_armada_operator"):
            target_view.perbarui_dropdown_armada_operator()
        elif hasattr(target_view, "perbarui_leaderboard"):
            target_view.perbarui_leaderboard()

