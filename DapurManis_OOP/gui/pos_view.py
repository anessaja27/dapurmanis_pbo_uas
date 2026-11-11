# ==============================================================================
# File: gui/pos_view.py
# Deskripsi: Tampilan Kasir POS & Katalog Menu Dapur Manis dengan Keranjang Belanja.
# ==============================================================================

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, Any, List

from services.bakery_manager import BakeryManager
from models.pesanan import PesananDineInTakeaway, PesananDelivery, PesananCustomCatering
from gui import theme


class PosView(tk.Frame):
    """
    Panel Kasir POS Dapur Manis dengan Keranjang Dinamis & Smart Voucher Diskon.
    """

    def __init__(self, parent: tk.Widget, manager: BakeryManager, on_pesanan_selesai_callback=None):
        super().__init__(parent, bg=theme.BG_MAIN)
        self.manager = manager
        self.on_pesanan_selesai = on_pesanan_selesai_callback
        self.cart_items: Dict[str, Dict[str, Any]] = {}

        self._bangun_tampilan()
        self.perbarui_katalog_tabel()

    def _bangun_tampilan(self) -> None:
        # Header Banner
        top_bar = tk.Frame(self, bg=theme.BG_CARD, padx=20, pady=12, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        top_bar.pack(fill=tk.X, padx=15, pady=(15, 10))

        tk.Label(
            top_bar,
            text="🥐 Kasir POS & Katalog Produk Dapur Manis",
            font=(theme.FONT_FAMILY, 13, "bold"),
            bg=theme.BG_CARD,
            fg=theme.PRIMARY
        ).pack(anchor="w")

        tk.Label(
            top_bar,
            text="Pilih varian kue dan pastry favorit pelanggan, terapkan voucher promo pintar, dan hitung kalkulasi otomatis.",
            font=(theme.FONT_FAMILY, 8),
            bg=theme.BG_CARD,
            fg=theme.TEXT_MUTED
        ).pack(anchor="w", pady=(2, 0))

        # Kontainer Utama 2 Kolom (Kiri: Katalog, Kanan: Keranjang)
        split = tk.Frame(self, bg=theme.BG_MAIN)
        split.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

        # ======================================================================
        # KOLOM KIRI: KATALOG PRODUK
        # ======================================================================
        left_box = tk.Frame(split, bg=theme.BG_CARD, highlightthickness=1, highlightbackground=theme.BORDER_COLOR, padx=14, pady=12)
        left_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        filter_row = tk.Frame(left_box, bg=theme.BG_CARD)
        filter_row.pack(fill=tk.X, pady=(0, 8))

        tk.Label(filter_row, text="Kategori:", font=(theme.FONT_FAMILY, 9, "bold"), bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(side=tk.LEFT, padx=(0, 6))
        self.var_filter = tk.StringVar(value="Semua")
        cb_filter = ttk.Combobox(filter_row, textvariable=self.var_filter, values=["Semua", "Cake & Tart", "Pastry & Croissant", "Donat Gourmet"], state="readonly", width=18)
        cb_filter.pack(side=tk.LEFT)
        cb_filter.bind("<<ComboboxSelected>>", lambda e: self.perbarui_katalog_tabel())

        # Tabel Katalog
        kolom = ("id", "nama", "kategori", "harga", "stok", "spesifikasi")
        self.tree_katalog = ttk.Treeview(left_box, columns=kolom, show="headings", height=12)
        self.tree_katalog.heading("id", text="ID")
        self.tree_katalog.heading("nama", text="Nama Produk")
        self.tree_katalog.heading("kategori", text="Kategori")
        self.tree_katalog.heading("harga", text="Harga Jual")
        self.tree_katalog.heading("stok", text="Stok")
        self.tree_katalog.heading("spesifikasi", text="Spesifikasi & Keunggulan")

        self.tree_katalog.column("id", width=55, anchor="center")
        self.tree_katalog.column("nama", width=160, anchor="w")
        self.tree_katalog.column("kategori", width=120, anchor="w")
        self.tree_katalog.column("harga", width=95, anchor="center")
        self.tree_katalog.column("stok", width=55, anchor="center")
        self.tree_katalog.column("spesifikasi", width=220, anchor="w")

        self.tree_katalog.pack(fill=tk.BOTH, expand=True, pady=6)

        # Tombol Tambah ke Keranjang
        action_row = tk.Frame(left_box, bg=theme.BG_CARD)
        action_row.pack(fill=tk.X, pady=(6, 0))

        tk.Label(action_row, text="Jumlah Beli:", font=(theme.FONT_FAMILY, 9), bg=theme.BG_CARD).pack(side=tk.LEFT, padx=(0, 6))
        self.spin_qty = tk.Spinbox(action_row, from_=1, to=50, width=5)
        self.spin_qty.pack(side=tk.LEFT, padx=(0, 10))

        btn_tambah_cart = tk.Button(
            action_row, text="🛒 Tambah ke Keranjang", bg=theme.PRIMARY, fg="white",
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=12, pady=6,
            command=self._aksi_tambah_ke_keranjang
        )
        btn_tambah_cart.pack(side=tk.LEFT)

        # ======================================================================
        # KOLOM KANAN: KERANJANG BELANJA & CHECKOUT
        # ======================================================================
        right_box = tk.Frame(split, bg=theme.BG_CARD, width=380, highlightthickness=1,
                             highlightbackground=theme.BORDER_COLOR, padx=14, pady=12)
        right_box.pack(side=tk.RIGHT, fill=tk.BOTH)
        right_box.pack_propagate(False)

        tk.Label(right_box, text="🛍️ Keranjang Pesanan", font=(theme.FONT_FAMILY, 11, "bold"),
                 bg=theme.BG_CARD, fg=theme.PRIMARY_DARK).pack(anchor="w")

        # List item keranjang
        self.txt_cart = tk.Text(right_box, height=6, bg="#faf4ed", fg=theme.TEXT_DARK, font=(theme.FONT_FAMILY, 8), relief="flat", padx=8, pady=6)
        self.txt_cart.pack(fill=tk.X, pady=6)

        # Form Pelanggan
        form_pel = tk.Frame(right_box, bg=theme.BG_CARD)
        form_pel.pack(fill=tk.X, pady=4)

        tk.Label(form_pel, text="Nama Pembeli:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=0, column=0, sticky="w", pady=2)
        self.ent_nama_pel = ttk.Entry(form_pel)
        self.ent_nama_pel.insert(0, "Pelanggan Manis")
        self.ent_nama_pel.grid(row=0, column=1, sticky="ew", pady=2)

        tk.Label(form_pel, text="Nomor WhatsApp:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=1, column=0, sticky="w", pady=2)
        self.ent_wa = ttk.Entry(form_pel)
        self.ent_wa.insert(0, "081234567890")
        self.ent_wa.grid(row=1, column=1, sticky="ew", pady=2)

        tk.Label(form_pel, text="Tipe Pesanan:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=2, column=0, sticky="w", pady=2)
        self.var_tipe_order = tk.StringVar(value="Takeaway (Ambil di Toko)")
        cb_tipe_order = ttk.Combobox(form_pel, textvariable=self.var_tipe_order, values=["Takeaway (Ambil di Toko)", "Delivery (Kurir Toko)", "Custom Event / Katering"], state="readonly")
        cb_tipe_order.grid(row=2, column=1, sticky="ew", pady=2)
        cb_tipe_order.bind("<<ComboboxSelected>>", lambda e: self._update_kalkulasi())

        tk.Label(form_pel, text="Voucher Promo:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=3, column=0, sticky="w", pady=2)
        self.var_voucher = tk.StringVar(value="TANPA VOUCHER")
        v_opts = ["TANPA VOUCHER"] + [f"{v.kode} - {v.nama_promo}" for v in self.manager.vouchers]
        self.cb_voucher = ttk.Combobox(form_pel, textvariable=self.var_voucher, values=v_opts, state="readonly")
        self.cb_voucher.grid(row=3, column=1, sticky="ew", pady=2)
        self.cb_voucher.bind("<<ComboboxSelected>>", lambda e: self._update_kalkulasi())

        form_pel.columnconfigure(1, weight=1)

        # Kotak Rincian Pembayaran (Method Overloading)
        box_bayar = tk.Frame(right_box, bg="#f8eee4", padx=10, pady=8, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        box_bayar.pack(fill=tk.X, pady=8)

        self.lbl_subtotal = tk.Label(box_bayar, text="Subtotal: Rp 0", font=(theme.FONT_FAMILY, 8), bg="#f8eee4", fg=theme.TEXT_DARK)
        self.lbl_subtotal.pack(anchor="w")

        self.lbl_diskon = tk.Label(box_bayar, text="Diskon: Rp 0", font=(theme.FONT_FAMILY, 8), bg="#f8eee4", fg=theme.ACCENT_GREEN)
        self.lbl_diskon.pack(anchor="w")

        self.lbl_ongkir = tk.Label(box_bayar, text="Ongkir & Layanan: Rp 0", font=(theme.FONT_FAMILY, 8), bg="#f8eee4", fg=theme.TEXT_MUTED)
        self.lbl_ongkir.pack(anchor="w")

        self.lbl_total = tk.Label(box_bayar, text="TOTAL BAYAR: Rp 0", font=(theme.FONT_FAMILY, 11, "bold"), bg="#f8eee4", fg=theme.PRIMARY)
        self.lbl_total.pack(anchor="w", pady=(3, 0))

        # Tombol Selesaikan Pembayaran
        btn_checkout = tk.Button(
            right_box, text="✨ Proses Transaksi & Cetak Struk", bg=theme.PRIMARY, fg="white",
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=10, pady=8,
            command=self._aksi_checkout
        )
        btn_checkout.pack(fill=tk.X, pady=(4, 2))

        btn_kosong = tk.Button(
            right_box, text="Hapus Semua Keranjang", bg="#f1f5f9", fg=theme.TEXT_MUTED,
            font=(theme.FONT_FAMILY, 8), relief="flat", padx=8, pady=4,
            command=self._aksi_kosongkan_keranjang
        )
        btn_kosong.pack(fill=tk.X)

    def perbarui_katalog_tabel(self) -> None:
        for r in self.tree_katalog.get_children():
            self.tree_katalog.delete(r)

        filter_kat = self.var_filter.get()
        for p in self.manager.katalog:
            if filter_kat != "Semua" and p.kategori != filter_kat:
                continue

            self.tree_katalog.insert("", tk.END, values=(
                p.id_produk,
                p.nama_produk,
                p.kategori,
                f"Rp {p.hitung_harga_jual():,.0f}",
                p.stok,
                p.get_tipe_spesifikasi()
            ))

    def _aksi_tambah_ke_keranjang(self) -> None:
        sel = self.tree_katalog.selection()
        if not sel:
            messagebox.showwarning("Pilih Produk", "Silakan klik produk pada tabel terlebih dahulu.")
            return

        vals = self.tree_katalog.item(sel[0], "values")
        id_p = vals[0]
        nama_p = vals[1]
        kat_p = vals[2]
        prod_obj = self.manager.cari_produk_by_id(id_p)
        if not prod_obj:
            return

        try:
            qty = int(self.spin_qty.get())
        except Exception:
            qty = 1

        if qty > prod_obj.stok:
            messagebox.showwarning("Stok Kurang", f"Stok hanya tersedia {prod_obj.stok} porsi!")
            return

        if id_p in self.cart_items:
            self.cart_items[id_p]["qty"] += qty
        else:
            self.cart_items[id_p] = {
                "id_produk": id_p,
                "nama": nama_p,
                "kategori": kat_p,
                "harga": prod_obj.hitung_harga_jual(),
                "qty": qty
            }

        self._render_cart_text()
        self._update_kalkulasi()

    def _render_cart_text(self) -> None:
        self.txt_cart.delete("1.0", tk.END)
        if not self.cart_items:
            self.txt_cart.insert(tk.END, "Keranjang masih kosong...")
            return

        lines = []
        for it in self.cart_items.values():
            sub = it["harga"] * it["qty"]
            lines.append(f"• {it['nama']} x{it['qty']} = Rp {sub:,.0f}")
        self.txt_cart.insert(tk.END, "\n".join(lines))

    def _update_kalkulasi(self) -> None:
        subtotal = sum(it["harga"] * it["qty"] for it in self.cart_items.values())

        v_raw = self.var_voucher.get()
        kode_v = v_raw.split(" - ")[0].strip() if " - " in v_raw else ""

        is_delivery = "Delivery" in self.var_tipe_order.get()
        jarak_km = 2.5 if is_delivery else 0.0

        # Demonstrasi Method Overloading: hitung_kalkulasi_pesanan()
        hasil = self.manager.hitung_kalkulasi_pesanan(subtotal, kode_v, jarak_km)

        self.lbl_subtotal.config(text=f"Subtotal: Rp {hasil['subtotal']:,.0f}")
        self.lbl_diskon.config(text=f"Potongan Voucher: -Rp {hasil['diskon']:,.0f}")
        self.lbl_ongkir.config(text=f"Ongkir Delivery: +Rp {hasil['ongkir']:,.0f}")
        self.lbl_total.config(text=f"TOTAL BAYAR: Rp {hasil['total_akhir']:,.0f}")

    def _aksi_kosongkan_keranjang(self) -> None:
        self.cart_items.clear()
        self._render_cart_text()
        self._update_kalkulasi()

    def _aksi_checkout(self) -> None:
        if not self.cart_items:
            messagebox.showwarning("Keranjang Kosong", "Belum ada kue yang dipilih!")
            return

        nama_pel = self.ent_nama_pel.get().strip()
        kontak = self.ent_wa.get().strip()
        tipe_ord = self.var_tipe_order.get()

        id_order = f"ORD-{len(self.manager.riwayat_pesanan) + 101}"

        if "Delivery" in tipe_ord:
            order_obj = PesananDelivery(id_order, nama_pel, kontak, "Surabaya", 2.5, "QRIS Instan")
        elif "Custom" in tipe_ord:
            order_obj = PesananCustomCatering(id_order, nama_pel, kontak, "Pesta Ulang Tahun", True)
        else:
            order_obj = PesananDineInTakeaway(id_order, nama_pel, kontak, "QRIS Instan")

        # Tambahkan item ke pesanan
        for it in self.cart_items.values():
            order_obj.tambah_item(it["id_produk"], it["nama"], it["kategori"], it["harga"], it["qty"])

        # Pasang voucher
        v_raw = self.var_voucher.get()
        if " - " in v_raw:
            kode_v = v_raw.split(" - ")[0].strip()
            v_obj = next((v for v in self.manager.vouchers if v.kode == kode_v), None)
            if v_obj:
                potongan = v_obj.hitung_potongan(order_obj.subtotal, order_obj.ongkos_kirim)
                order_obj.set_voucher(kode_v, potongan)

        order_obj.set_status_proses("Sedang Dipanggang")

        # Simpan ke manager (otomatis kurangi stok)
        try:
            self.manager.buat_pesanan_baru(order_obj)
            self.perbarui_katalog_tabel()
            self._aksi_kosongkan_keranjang()

            messagebox.showinfo(
                "Pesanan Berhasil Diproses!",
                f"🎉 Transaksi Sukses!\n\n"
                f"ID Pesanan: {order_obj.id_pesanan}\n"
                f"Pelanggan: {order_obj.nama_pelanggan}\n"
                f"Tipe: {order_obj.get_tipe_pesanan()}\n"
                f"Total Bayar: Rp {order_obj.hitung_total_akhir():,.0f}\n\n"
                f"Status: Pesanan telah diteruskan ke Dapur Bakery untuk dipanggang!"
            )

            if self.on_pesanan_selesai:
                self.on_pesanan_selesai()

        except ValueError as ve:
            messagebox.showerror("Gagal Checkout", str(ve))

