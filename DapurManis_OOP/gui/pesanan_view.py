# ==============================================================================
# File: gui/pesanan_view.py
# Deskripsi: Tampilan Manajemen Antrean Dapur & Status Pesanan Dapur Manis.
# ==============================================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional

from services.bakery_manager import BakeryManager
from gui import theme


class PesananView(tk.Frame):
    """
    Panel Antrean Dapur & Pipeline Status Pesanan (Kitchen Display System).
    """

    def __init__(self, parent: tk.Widget, manager: BakeryManager):
        super().__init__(parent, bg=theme.BG_MAIN)
        self.manager = manager

        self._bangun_tampilan()
        self.perbarui_tabel_pesanan()

    def _bangun_tampilan(self) -> None:
        # Header Banner
        top_bar = tk.Frame(self, bg=theme.BG_CARD, padx=20, pady=12, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        top_bar.pack(fill=tk.X, padx=15, pady=(15, 10))

        tk.Label(
            top_bar,
            text="👩‍🍳 Antrean Dapur & Status Pesanan (Kitchen Pipeline)",
            font=(theme.FONT_FAMILY, 13, "bold"),
            bg=theme.BG_CARD,
            fg=theme.PRIMARY
        ).pack(anchor="w")

        tk.Label(
            top_bar,
            text="Pantau tahapan baking dari adonan hingga siap kirim/ambil oleh pelanggan.",
            font=(theme.FONT_FAMILY, 8),
            bg=theme.BG_CARD,
            fg=theme.TEXT_MUTED
        ).pack(anchor="w", pady=(2, 0))

        # Toolbar Aksi
        toolbar = tk.Frame(self, bg=theme.BG_MAIN)
        toolbar.pack(fill=tk.X, padx=15, pady=(0, 10))

        btn_panggang = tk.Button(
            toolbar, text="🔥 Mulai Panggang Adonan", bg=theme.ACCENT_GOLD, fg=theme.TEXT_DARK,
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=10, pady=6,
            command=lambda: self._ubah_status_terpilih("Sedang Dipanggang")
        )
        btn_panggang.pack(side=tk.LEFT, padx=(0, 6))

        btn_siap = tk.Button(
            toolbar, text="📦 Siap Kirim / Ambil", bg="#2563eb", fg="white",
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=10, pady=6,
            command=lambda: self._ubah_status_terpilih("Siap Diambil/Kirim")
        )
        btn_siap.pack(side=tk.LEFT, padx=(0, 6))

        btn_selesai = tk.Button(
            toolbar, text="✅ Selesaikan Pesanan", bg=theme.ACCENT_GREEN, fg="white",
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=10, pady=6,
            command=lambda: self._ubah_status_terpilih("Selesai")
        )
        btn_selesai.pack(side=tk.LEFT, padx=(0, 6))

        btn_refresh = tk.Button(
            toolbar, text="🔄 Segarkan Data", bg="#f1f5f9", fg=theme.TEXT_DARK,
            font=(theme.FONT_FAMILY, 9), relief="flat", padx=10, pady=6,
            command=self.perbarui_tabel_pesanan
        )
        btn_refresh.pack(side=tk.RIGHT)

        # Tabel Antrean
        table_box = tk.Frame(self, bg=theme.BG_CARD, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        table_box.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

        kolom = ("id", "pelanggan", "tipe", "items", "total", "status", "waktu")
        self.tree_order = ttk.Treeview(table_box, columns=kolom, show="headings", height=12)

        self.tree_order.heading("id", text="ID Pesanan")
        self.tree_order.heading("pelanggan", text="Nama Pelanggan")
        self.tree_order.heading("tipe", text="Tipe Layanan")
        self.tree_order.heading("items", text="Rincian Item Kue")
        self.tree_order.heading("total", text="Total Tagihan")
        self.tree_order.heading("status", text="Status Saat Ini")
        self.tree_order.heading("waktu", text="Waktu Transaksi")

        self.tree_order.column("id", width=85, anchor="center")
        self.tree_order.column("pelanggan", width=140, anchor="w")
        self.tree_order.column("tipe", width=140, anchor="center")
        self.tree_order.column("items", width=260, anchor="w")
        self.tree_order.column("total", width=110, anchor="center")
        self.tree_order.column("status", width=130, anchor="center")
        self.tree_order.column("waktu", width=130, anchor="center")

        scrollbar = ttk.Scrollbar(table_box, orient=tk.VERTICAL, command=self.tree_order.yview)
        self.tree_order.configure(yscrollcommand=scrollbar.set)

        self.tree_order.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def perbarui_tabel_pesanan(self) -> None:
        for r in self.tree_order.get_children():
            self.tree_order.delete(r)

        for p in reversed(self.manager.riwayat_pesanan):
            rincian = ", ".join([f"{it['nama']} (x{it['qty']})" for it in p.get_items()])
            self.tree_order.insert("", tk.END, values=(
                p.id_pesanan,
                p.nama_pelanggan,
                p.get_tipe_pesanan(),
                rincian,
                f"Rp {p.hitung_total_akhir():,.0f}",
                p.status_proses,
                p.to_dict().get("waktu_dibuat", "")
            ))

    def _ubah_status_terpilih(self, status_baru: str) -> None:
        sel = self.tree_order.selection()
        if not sel:
            messagebox.showwarning("Pilih Data", "Pilih salah satu pesanan terlebih dahulu.")
            return

        vals = self.tree_order.item(sel[0], "values")
        id_order = vals[0]
        self.manager.ubah_status_pesanan(id_order, status_baru)
        self.perbarui_tabel_pesanan()
        messagebox.showinfo("Status Diperbarui", f"Status pesanan {id_order} berhasil diubah menjadi: '{status_baru}'")

