# ==============================================================================
# File: gui/finance_view.py
# Deskripsi: Tampilan Analitik Finansial, KPI Penjualan, & Ekspor Data Dapur Manis.
# ==============================================================================

import tkinter as tk
from tkinter import messagebox

from services.bakery_manager import BakeryManager
from services.report_service import ReportService
from gui import theme


class FinanceView(tk.Frame):
    """
    Panel Laporan Finansial, KPI Omzet Penjualan, dan Layanan Ekspor Berkas CSV & JSON.
    """

    def __init__(self, parent: tk.Widget, manager: BakeryManager):
        super().__init__(parent, bg=theme.BG_MAIN)
        self.manager = manager
        self.report_service = ReportService(manager)

        self._bangun_tampilan()
        self.perbarui_kpi()

    def _bangun_tampilan(self) -> None:
        top_bar = tk.Frame(self, bg=theme.BG_CARD, padx=20, pady=12, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        top_bar.pack(fill=tk.X, padx=15, pady=(15, 10))

        tk.Label(
            top_bar,
            text="📈 Laporan Finansial, Analitik Omzet & Ekspor Data",
            font=(theme.FONT_FAMILY, 13, "bold"),
            bg=theme.BG_CARD,
            fg=theme.PRIMARY
        ).pack(anchor="w")

        tk.Label(
            top_bar,
            text="Ringkasan pendapatan penjualan toko kue dan ekspor berkas data resmi.",
            font=(theme.FONT_FAMILY, 8),
            bg=theme.BG_CARD,
            fg=theme.TEXT_MUTED
        ).pack(anchor="w", pady=(2, 0))

        # Kontainer 4 Kartu KPI
        kpi_row = tk.Frame(self, bg=theme.BG_MAIN)
        kpi_row.pack(fill=tk.X, padx=15, pady=(0, 15))

        self.card_omzet = self._buat_card(kpi_row, "Total Pendapatan", "Rp 0", "💰 Omzet Penjualan", theme.PRIMARY)
        self.card_pesanan = self._buat_card(kpi_row, "Total Pesanan", "0 Transaksi", "🧾 Volume Order", "#2563eb")
        self.card_terjual = self._buat_card(kpi_row, "Total Kue Terjual", "0 Porsi", "🧁 Terjual", theme.ACCENT_BROWN)
        self.card_avg = self._buat_card(kpi_row, "Rata-rata Order", "Rp 0", "📊 Average Basket", theme.ACCENT_GREEN)

        self.card_omzet.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))
        self.card_pesanan.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))
        self.card_terjual.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 8))
        self.card_avg.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # Kontainer Ekspor & Diagram
        bottom_box = tk.Frame(self, bg=theme.BG_CARD, highlightthickness=1, highlightbackground=theme.BORDER_COLOR, padx=16, pady=14)
        bottom_box.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

        tk.Label(bottom_box, text="Ekspor Berkas & Audit Toko Dapur Manis", font=(theme.FONT_FAMILY, 10, "bold"),
                 bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(anchor="w")

        btn_row = tk.Frame(bottom_box, bg=theme.BG_CARD)
        btn_row.pack(fill=tk.X, pady=(10, 15))

        btn_csv = tk.Button(
            btn_row, text="📥 Ekspor Laporan Penjualan (CSV)", bg=theme.PRIMARY, fg="white",
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=14, pady=8,
            command=self._aksi_ekspor_csv
        )
        btn_csv.pack(side=tk.LEFT, padx=(0, 10))

        btn_json = tk.Button(
            btn_row, text="📊 Ekspor Audit Lengkap Toko (JSON)", bg="#2563eb", fg="white",
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=14, pady=8,
            command=self._aksi_ekspor_json
        )
        btn_json.pack(side=tk.LEFT)

        # Kanvas Grafik Omzet Kategori
        tk.Label(bottom_box, text="Grafik Penjualan per Kategori Bakery", font=(theme.FONT_FAMILY, 9, "bold"),
                 bg=theme.BG_CARD, fg=theme.TEXT_MUTED).pack(anchor="w")

        self.chart_canvas = tk.Canvas(bottom_box, bg="#faf4ed", height=150, highlightthickness=0)
        self.chart_canvas.pack(fill=tk.BOTH, expand=True, pady=(6, 0))

    def _buat_card(self, parent, judul, nilai, sub, aksen):
        card = tk.Frame(parent, bg=theme.BG_CARD, padx=12, pady=10, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        strip = tk.Frame(card, bg=aksen, height=3)
        strip.pack(fill=tk.X, side=tk.TOP, pady=(0, 6))

        tk.Label(card, text=judul, font=(theme.FONT_FAMILY, 8), bg=theme.BG_CARD, fg=theme.TEXT_MUTED).pack(anchor="w")
        lbl_v = tk.Label(card, text=nilai, font=(theme.FONT_FAMILY, 14, "bold"), bg=theme.BG_CARD, fg=theme.TEXT_DARK)
        lbl_v.pack(anchor="w", pady=(2, 2))
        tk.Label(card, text=sub, font=(theme.FONT_FAMILY, 7), bg=theme.BG_CARD, fg=aksen).pack(anchor="w")

        card._lbl_v = lbl_v
        return card

    def perbarui_kpi(self) -> None:
        stats = self.manager.hitung_ringkasan_bisnis()
        self.card_omzet._lbl_v.config(text=f"Rp {stats['total_pendapatan']:,.0f}")
        self.card_pesanan._lbl_v.config(text=f"{stats['total_pesanan']} Order")
        self.card_terjual._lbl_v.config(text=f"{stats['total_kue_terjual']} Porsi")
        self.card_avg._lbl_v.config(text=f"Rp {stats['rata_rata_pesanan']:,.0f}")

        self._gambar_chart()

    def _gambar_chart(self) -> None:
        self.chart_canvas.delete("all")
        # Hitung penjualan per kategori
        kat_terjual = {"Cake & Tart": 0, "Pastry & Croissant": 0, "Donat Gourmet": 0}
        for p in self.manager.katalog:
            if p.kategori in kat_terjual:
                kat_terjual[p.kategori] += p.total_terjual

        w = 480
        h = 130
        x0 = 40
        y_bottom = 100
        bar_w = 45
        gap = 130

        self.chart_canvas.create_line(x0 - 10, y_bottom, w - 20, y_bottom, fill="#d6c2b4")

        warna_list = [theme.PRIMARY, theme.ACCENT_BROWN, theme.ACCENT_GOLD]

        for i, (k, jml) in enumerate(kat_terjual.items()):
            bx = x0 + (i * gap)
            bar_h = min(80, max(10, jml * 8))

            self.chart_canvas.create_rectangle(bx, y_bottom - bar_h, bx + bar_w, y_bottom, fill=warna_list[i], outline="")
            self.chart_canvas.create_text(bx + bar_w/2, y_bottom - bar_h - 8, text=f"{jml} Terjual", font=(theme.FONT_FAMILY, 8, "bold"), fill=warna_list[i])
            self.chart_canvas.create_text(bx + bar_w/2, y_bottom + 12, text=k.split(" ")[0], font=(theme.FONT_FAMILY, 8, "bold"), fill=theme.TEXT_DARK)

    def _aksi_ekspor_csv(self) -> None:
        try:
            fp = self.report_service.ekspor_penjualan_ke_csv()
            messagebox.showinfo("Ekspor Sukses", f"Data berhasil disimpan di:\n{fp}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _aksi_ekspor_json(self) -> None:
        try:
            fp = self.report_service.ekspor_audit_bakery_ke_json()
            messagebox.showinfo("Ekspor Sukses", f"Audit JSON berhasil disimpan di:\n{fp}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

