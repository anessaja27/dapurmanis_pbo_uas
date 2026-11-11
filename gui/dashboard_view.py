# ==============================================================================
# File: gui/dashboard_view.py
# Deskripsi: Tampilan Dashboard Utama & Indikator Kinerja Utama (KPI) Lingkungan.
# Menampilkan metrik reduksi emisi, pohon diselamatkan, dan status logistik.
# ==============================================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable

from services.logistics_manager import LogisticsManager
from services.report_service import ReportService
from gui import theme


class DashboardView(tk.Frame):
    """
    Panel Dashboard Utama dengan Kartu Metrik (Cards) dan Tabel Ringkasan Aktivitas.
    """

    def __init__(self, parent: tk.Widget, manager: LogisticsManager, 
                 navigasi_callback: Callable[[str], None]):
        super().__init__(parent, bg=theme.BG_MAIN)
        self.manager = manager
        self.report_service = ReportService(manager)
        self.navigasi_callback = navigasi_callback

        self._bangun_tampilan()
        self.perbarui_data()

    def _bangun_tampilan(self) -> None:
        # Header Banner
        header_frame = tk.Frame(self, bg=theme.BG_CARD, padx=20, pady=16, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        header_frame.pack(fill=tk.X, padx=20, pady=(20, 15))

        tk.Label(
            header_frame,
            text="🌿 EcoLogix UNESA - Smart Green Campus Logistics",
            font=(theme.FONT_FAMILY, 15, "bold"),
            bg=theme.BG_CARD,
            fg=theme.PRIMARY_DARK
        ).pack(anchor="w")

        tk.Label(
            header_frame,
            text="Sistem Manajemen Logistik Terpadu & Reduksi Emisi Kampus Berkelanjutan Universitas Negeri Surabaya",
            font=(theme.FONT_FAMILY, 9),
            bg=theme.BG_CARD,
            fg=theme.TEXT_MUTED
        ).pack(anchor="w", pady=(3, 0))

        # Kontainer 4 Kartu KPI Metrik
        kpi_container = tk.Frame(self, bg=theme.BG_MAIN)
        kpi_container.pack(fill=tk.X, padx=20, pady=(0, 15))

        self.card_karbon = self._buat_kpi_card(kpi_container, "Total Emisi Dihemat", "0.0 kg CO2", "🌱 Reduksi Polusi Kampus", theme.PRIMARY)
        self.card_pohon = self._buat_kpi_card(kpi_container, "Setara Pohon Diselamatkan", "0 Pohon", "🌳 Daya Serap Alamiah", theme.ACCENT_BLUE)
        self.card_trip = self._buat_kpi_card(kpi_container, "Pengiriman Selesai", "0 Trip", "📦 Efisiensi Rute Terpadu", theme.ACCENT_ORANGE)
        self.card_armada = self._buat_kpi_card(kpi_container, "Armada Tersedia", "0 Unit", "⚡ Siap Beroperasi", theme.ACCENT_PURPLE)

        self.card_karbon.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))
        self.card_pohon.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))
        self.card_trip.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))
        self.card_armada.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Kontainer Aksi Cepat & Ekspor
        action_bar = tk.Frame(self, bg=theme.BG_MAIN)
        action_bar.pack(fill=tk.X, padx=20, pady=(0, 12))

        tk.Label(
            action_bar,
            text="Riwayat Pengiriman & Logistik Daur Ulang",
            font=(theme.FONT_FAMILY, 11, "bold"),
            bg=theme.BG_MAIN,
            fg=theme.TEXT_DARK
        ).pack(side=tk.LEFT, pady=4)

        btn_refresh = tk.Button(
            action_bar, text="🔄 Segarkan Data", bg="#f1f5f9", fg=theme.TEXT_DARK,
            font=(theme.FONT_FAMILY, 8, "bold"), relief="flat", padx=10, pady=4,
            command=self.perbarui_data
        )
        btn_refresh.pack(side=tk.RIGHT, padx=4)

        btn_csv = tk.Button(
            action_bar, text="📥 Ekspor CSV", bg=theme.PRIMARY, fg="white",
            font=(theme.FONT_FAMILY, 8, "bold"), relief="flat", padx=10, pady=4,
            command=self._aksi_ekspor_csv
        )
        btn_csv.pack(side=tk.RIGHT, padx=4)

        btn_json = tk.Button(
            action_bar, text="📊 Ekspor Audit JSON", bg=theme.ACCENT_BLUE, fg="white",
            font=(theme.FONT_FAMILY, 8, "bold"), relief="flat", padx=10, pady=4,
            command=self._aksi_ekspor_json
        )
        btn_json.pack(side=tk.RIGHT, padx=4)

        # Tabel Aktivitas Pengiriman
        table_frame = tk.Frame(self, bg=theme.BG_CARD, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))

        kolom = ("id", "tipe", "pengirim", "asal", "tujuan", "berat", "kategori", "status", "armada")
        self.tree = ttk.Treeview(table_frame, columns=kolom, show="headings", height=8)

        self.tree.heading("id", text="ID Layanan")
        self.tree.heading("tipe", text="Tipe Layanan")
        self.tree.heading("pengirim", text="Nama Pengirim")
        self.tree.heading("asal", text="Asal Gedung")
        self.tree.heading("tujuan", text="Tujuan Gedung")
        self.tree.heading("berat", text="Muatan (kg)")
        self.tree.heading("kategori", text="Kategori")
        self.tree.heading("status", text="Status")
        self.tree.heading("armada", text="Armada")

        self.tree.column("id", width=80, anchor="center")
        self.tree.column("tipe", width=110, anchor="center")
        self.tree.column("pengirim", width=150, anchor="w")
        self.tree.column("asal", width=160, anchor="w")
        self.tree.column("tujuan", width=160, anchor="w")
        self.tree.column("berat", width=90, anchor="center")
        self.tree.column("kategori", width=180, anchor="w")
        self.tree.column("status", width=120, anchor="center")
        self.tree.column("armada", width=100, anchor="center")

        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def _buat_kpi_card(self, parent: tk.Widget, judul: str, nilai: str, sub: str, aksen_warna: str) -> tk.Frame:
        card = tk.Frame(parent, bg=theme.BG_CARD, padx=14, pady=12, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        
        # Strip aksen warna di atas
        strip = tk.Frame(card, bg=aksen_warna, height=4)
        strip.pack(fill=tk.X, side=tk.TOP, pady=(0, 8))

        lbl_judul = tk.Label(card, text=judul, font=(theme.FONT_FAMILY, 9), bg=theme.BG_CARD, fg=theme.TEXT_MUTED)
        lbl_judul.pack(anchor="w")

        lbl_nilai = tk.Label(card, text=nilai, font=(theme.FONT_FAMILY, 16, "bold"), bg=theme.BG_CARD, fg=theme.TEXT_DARK)
        lbl_nilai.pack(anchor="w", pady=(2, 4))

        lbl_sub = tk.Label(card, text=sub, font=(theme.FONT_FAMILY, 8), bg=theme.BG_CARD, fg=aksen_warna)
        lbl_sub.pack(anchor="w")

        card._label_nilai = lbl_nilai
        return card

    def perbarui_data(self) -> None:
        """Memperbarui nilai kartu metrik dan baris tabel dari data terbaru."""
        stats = self.manager.hitung_statistik_kpi()

        self.card_karbon._label_nilai.config(text=f"{stats['total_karbon_dihemat_kg']} kg CO2")
        self.card_pohon._label_nilai.config(text=f"{stats['pohon_setara']} Pohon")
        self.card_trip._label_nilai.config(text=f"{stats['total_trip_selesai']} Trip")
        self.card_armada._label_nilai.config(text=f"{stats['armada_tersedia']} / {stats['total_armada']}")

        # Bersihkan tabel
        for row in self.tree.get_children():
            self.tree.delete(row)

        for lay in reversed(self.manager.daftar_layanan):
            self.tree.insert("", tk.END, values=(
                lay.id_layanan,
                lay.get_tipe_layanan(),
                lay.nama_pengirim,
                lay.asal,
                lay.tujuan,
                f"{lay.berat_muatan_kg:.1f}",
                lay.kategori_sampah,
                lay.status,
                lay.armada_assigned
            ))

    def _aksi_ekspor_csv(self) -> None:
        try:
            path_file = self.report_service.ekspor_layanan_ke_csv()
            messagebox.showinfo("Ekspor Berhasil", f"Data layanan berhasil diekspor ke:\n{path_file}")
        except Exception as e:
            messagebox.showerror("Error Ekspor", f"Gagal mengekspor data: {str(e)}")

    def _aksi_ekspor_json(self) -> None:
        try:
            path_file = self.report_service.ekspor_audit_lengkap_ke_json()
            messagebox.showinfo("Ekspor Berhasil", f"Laporan Audit Lengkap berhasil disimpan di:\n{path_file}")
        except Exception as e:
            messagebox.showerror("Error Ekspor", f"Gagal mengekspor JSON: {str(e)}")

