# ==============================================================================
# File: gui/inventory_view.py
# Deskripsi: Tampilan Manajemen Stok Produk Bakery (60 SKU Varian Porsi),
# Voucher Promo Aktif & Kuota, serta Pohon Taksonomi Resep Bahan (Tree).
# ==============================================================================

import tkinter as tk
from tkinter import ttk, messagebox

from services.bakery_manager import BakeryManager
from models.produk_cake import CakeTart
from models.produk_pastry import PastryCroissant
from models.produk_donut import DonatGourmet
from models.produk_cookies import CookiesMacaron
from gui import theme


class InventoryView(tk.Frame):
    """
    Panel Manajemen Stok Gudang (60 SKU), Voucher Promo, & Visualisasi Tree Resep.
    """

    def __init__(self, parent: tk.Widget, manager: BakeryManager):
        super().__init__(parent, bg=theme.BG_MAIN)
        self.manager = manager

        self._bangun_tampilan()
        self.perbarui_tabel_stok()

    def _bangun_tampilan(self) -> None:
        top_bar = tk.Frame(self, bg=theme.BG_CARD, padx=20, pady=12, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        top_bar.pack(fill=tk.X, padx=15, pady=(15, 10))

        tk.Label(
            top_bar,
            text="📦 Manajemen Stok (60 Varian Porsi), Voucher & Taksonomi Resep (Tree)",
            font=(theme.FONT_FAMILY, 13, "bold"),
            bg=theme.BG_CARD,
            fg=theme.PRIMARY
        ).pack(anchor="w")

        tk.Label(
            top_bar,
            text="Implementasi Encapsulation (Validasi Setter HPP/Stok) & Struktur Data Tree Pre-Order Traversal.",
            font=(theme.FONT_FAMILY, 8),
            bg=theme.BG_CARD,
            fg=theme.TEXT_MUTED
        ).pack(anchor="w", pady=(2, 0))

        split = tk.Frame(self, bg=theme.BG_MAIN)
        split.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

        left_box = tk.Frame(split, bg=theme.BG_CARD, highlightthickness=1, highlightbackground=theme.BORDER_COLOR, padx=12, pady=10)
        left_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        tk.Label(left_box, text="Daftar Stok Produk & Varian Porsi (Slice / Half / Whole)", font=(theme.FONT_FAMILY, 10, "bold"), bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(anchor="w")

        kolom = ("id", "nama", "kategori", "varian", "hpp", "harga_jual", "stok")
        self.tree_stok = ttk.Treeview(left_box, columns=kolom, show="headings", height=12)
        self.tree_stok.heading("id", text="ID")
        self.tree_stok.heading("nama", text="Nama Produk")
        self.tree_stok.heading("kategori", text="Kategori")
        self.tree_stok.heading("varian", text="Porsi")
        self.tree_stok.heading("hpp", text="Modal HPP")
        self.tree_stok.heading("harga_jual", text="Harga Jual")
        self.tree_stok.heading("stok", text="Stok")

        self.tree_stok.column("id", width=55, anchor="center")
        self.tree_stok.column("nama", width=155, anchor="w")
        self.tree_stok.column("kategori", width=110, anchor="w")
        self.tree_stok.column("varian", width=65, anchor="center")
        self.tree_stok.column("hpp", width=85, anchor="center")
        self.tree_stok.column("harga_jual", width=85, anchor="center")
        self.tree_stok.column("stok", width=50, anchor="center")

        self.tree_stok.pack(fill=tk.BOTH, expand=True, pady=6)

        btn_row = tk.Frame(left_box, bg=theme.BG_CARD)
        btn_row.pack(fill=tk.X)

        btn_tambah_prod = tk.Button(
            btn_row, text="➕ Daftarkan Produk Baru", bg=theme.PRIMARY, fg="white",
            font=(theme.FONT_FAMILY, 8, "bold"), relief="flat", padx=10, pady=5,
            command=self._dialog_tambah_produk
        )
        btn_tambah_prod.pack(side=tk.LEFT, padx=(0, 6))

        btn_tambah_stok = tk.Button(
            btn_row, text="📥 Tambah Stok +10", bg="#2563eb", fg="white",
            font=(theme.FONT_FAMILY, 8, "bold"), relief="flat", padx=10, pady=5,
            command=self._aksi_tambah_stok_cepat
        )
        btn_tambah_stok.pack(side=tk.LEFT)

        right_box = tk.Frame(split, bg=theme.BG_CARD, width=390, highlightthickness=1,
                             highlightbackground=theme.BORDER_COLOR, padx=12, pady=10)
        right_box.pack(side=tk.RIGHT, fill=tk.BOTH)
        right_box.pack_propagate(False)

        tk.Label(right_box, text="🌳 Pohon Taksonomi Resep & Bahan Baku", font=(theme.FONT_FAMILY, 10, "bold"),
                 bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(anchor="w")

        self.txt_tree = tk.Text(right_box, height=11, bg="#faf4ed", fg=theme.TEXT_DARK, font=("Consolas", 8),
                                wrap=tk.NONE, relief="flat", padx=8, pady=6)
        self.txt_tree.pack(fill=tk.BOTH, expand=True, pady=(4, 10))
        self._render_tree_text()

        tk.Label(right_box, text="🎟️ Daftar Voucher Promo & Kuota", font=(theme.FONT_FAMILY, 10, "bold"),
                 bg=theme.BG_CARD, fg=theme.PRIMARY).pack(anchor="w")

        self.txt_voucher = tk.Text(right_box, height=6, bg="#faf4ed", fg=theme.TEXT_DARK, font=("Consolas", 8),
                                   wrap=tk.NONE, relief="flat", padx=8, pady=6)
        self.txt_voucher.pack(fill=tk.X, pady=(4, 0))
        self._render_voucher_text()

    def perbarui_tabel_stok(self) -> None:
        for r in self.tree_stok.get_children():
            self.tree_stok.delete(r)

        for p in self.manager.katalog:
            for v in p.get_varian_porsi():
                self.tree_stok.insert("", tk.END, values=(
                    p.id_produk,
                    p.nama_produk,
                    p.kategori,
                    v["kode_porsi"].upper(),
                    f"Rp {v['harga_modal']:,.0f}",
                    f"Rp {v['harga_jual']:,.0f}",
                    v["stok"]
                ))
        self._render_voucher_text()

    def _render_tree_text(self) -> None:
        lines = self.manager.tree_resep.root.traverse_preorder()
        self.txt_tree.config(state=tk.NORMAL)
        self.txt_tree.delete("1.0", tk.END)
        self.txt_tree.insert(tk.END, "\n".join(lines))
        self.txt_tree.config(state=tk.DISABLED)

    def _render_voucher_text(self) -> None:
        lines = []
        for v in self.manager.vouchers:
            lines.append(f"[{v.status_voucher:8}] {v.kode:11} | Kuota: {v.kuota:3} | Min: Rp {v.min_belanja:,.0f}")
        self.txt_voucher.config(state=tk.NORMAL)
        self.txt_voucher.delete("1.0", tk.END)
        self.txt_voucher.insert(tk.END, "\n".join(lines))
        self.txt_voucher.config(state=tk.DISABLED)

    def _aksi_tambah_stok_cepat(self) -> None:
        sel = self.tree_stok.selection()
        if not sel:
            messagebox.showwarning("Pilih Data", "Pilih baris varian produk yang ingin ditambah stoknya.")
            return
        vals = self.tree_stok.item(sel[0], "values")
        id_p = vals[0]
        kode_porsi = vals[3].lower()
        self.manager.update_stok_produk(id_p, 10, kode_porsi)
        self.perbarui_tabel_stok()
        messagebox.showinfo("Sukses", f"Stok {id_p} ({kode_porsi.upper()}) berhasil ditambah +10 unit.")

    def _dialog_tambah_produk(self) -> None:
        dialog = tk.Toplevel(self)
        dialog.title("Tambah Menu Bakery Baru - Dapur Manis")
        dialog.geometry("420x380")
        dialog.configure(bg=theme.BG_CARD)
        dialog.grab_set()

        tk.Label(dialog, text="Pendaftaran Produk Bakery Baru (Inheritance)", font=(theme.FONT_FAMILY, 10, "bold"),
                 bg=theme.BG_CARD, fg=theme.PRIMARY).pack(pady=(12, 8))

        form = tk.Frame(dialog, bg=theme.BG_CARD, padx=16)
        form.pack(fill=tk.BOTH, expand=True)

        tk.Label(form, text="Kategori (Inheritance):", bg=theme.BG_CARD).grid(row=0, column=0, sticky="w", pady=3)
        var_kat = tk.StringVar(value="Cake & Tart")
        cb_kat = ttk.Combobox(form, textvariable=var_kat, values=["Cake & Tart", "Artisan Pastry", "Donat Empuk", "Cookies & Macaron"], state="readonly")
        cb_kat.grid(row=0, column=1, sticky="ew", pady=3)

        tk.Label(form, text="ID Produk:", bg=theme.BG_CARD).grid(row=1, column=0, sticky="w", pady=3)
        ent_id = ttk.Entry(form)
        ent_id.insert(0, f"DM-{len(self.manager.katalog) + 1:02d}")
        ent_id.grid(row=1, column=1, sticky="ew", pady=3)

        tk.Label(form, text="Nama Kue:", bg=theme.BG_CARD).grid(row=2, column=0, sticky="w", pady=3)
        ent_nama = ttk.Entry(form)
        ent_nama.insert(0, "Choco Berry Gateau")
        ent_nama.grid(row=2, column=1, sticky="ew", pady=3)

        tk.Label(form, text="HPP Produksi (Rp):", bg=theme.BG_CARD).grid(row=3, column=0, sticky="w", pady=3)
        ent_hpp = ttk.Entry(form)
        ent_hpp.insert(0, "35000")
        ent_hpp.grid(row=3, column=1, sticky="ew", pady=3)

        tk.Label(form, text="Margin (%) :", bg=theme.BG_CARD).grid(row=4, column=0, sticky="w", pady=3)
        ent_margin = ttk.Entry(form)
        ent_margin.insert(0, "40")
        ent_margin.grid(row=4, column=1, sticky="ew", pady=3)

        tk.Label(form, text="Stok Awal:", bg=theme.BG_CARD).grid(row=5, column=0, sticky="w", pady=3)
        ent_stok = ttk.Entry(form)
        ent_stok.insert(0, "15")
        ent_stok.grid(row=5, column=1, sticky="ew", pady=3)

        form.columnconfigure(1, weight=1)

        def simpan():
            try:
                id_val = ent_id.get().strip()
                nama_val = ent_nama.get().strip()
                hpp_val = float(ent_hpp.get())
                margin_val = float(ent_margin.get())
                stok_val = int(ent_stok.get())
                kat_val = var_kat.get()

                if "Cake" in kat_val:
                    obj = CakeTart(id_val, nama_val, hpp_val, margin_val, stok_val, 18, "Ganache Chocolate")
                elif "Pastry" in kat_val:
                    obj = PastryCroissant(id_val, nama_val, hpp_val, margin_val, stok_val, 27, 3)
                elif "Cookies" in kat_val:
                    obj = CookiesMacaron(id_val, nama_val, hpp_val, margin_val, stok_val, "Belgian Choco & Almond", True)
                else:
                    obj = DonatGourmet(id_val, nama_val, hpp_val, margin_val, stok_val, "Berry Glaze", "Choco Cream")

                self.manager.tambah_produk_baru(obj)
                self.perbarui_tabel_stok()
                dialog.destroy()
                messagebox.showinfo("Sukses", f"Menu {nama_val} berhasil ditambahkan!")
            except ValueError as ve:
                messagebox.showerror("Validasi Encapsulation Gagal", str(ve))

        btn_save = tk.Button(dialog, text="Simpan Produk", bg=theme.PRIMARY, fg="white",
                             font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=14, pady=6, command=simpan)
        btn_save.pack(pady=12)
