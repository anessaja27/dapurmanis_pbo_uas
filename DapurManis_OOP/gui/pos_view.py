# ==============================================================================
# File: gui/pos_view.py
# Deskripsi: Tampilan Kasir POS & Katalog Menu Dapur Manis dengan Pilihan
# Varian Porsi (Slice/Half/Whole), Multi Add-on, Tulisan Kue, Smart Voucher,
# Metode Pembayaran, dan Kalkulasi Ongkir Dijkstra/fn_hitung_ongkir.
# ==============================================================================

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from typing import Dict, Any, List

from services.bakery_manager import BakeryManager
from models.pesanan import PesananDineInTakeaway, PesananDelivery, PesananCustomCatering
from gui import theme


class PosView(tk.Frame):
    """
    Panel Kasir POS Dapur Manis dengan Varian Porsi, Multi Add-on, & Smart Voucher.
    """

    def __init__(self, parent: tk.Widget, manager: BakeryManager, on_pesanan_selesai_callback=None):
        super().__init__(parent, bg=theme.BG_MAIN)
        self.manager = manager
        self.on_pesanan_selesai = on_pesanan_selesai_callback
        self.cart_items: List[Dict[str, Any]] = []
        self.selected_addons: Dict[str, tk.BooleanVar] = {}

        self._bangun_tampilan()
        self.perbarui_katalog_tabel()

    def _bangun_tampilan(self) -> None:
        # Header Banner
        top_bar = tk.Frame(self, bg=theme.BG_CARD, padx=20, pady=10, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        top_bar.pack(fill=tk.X, padx=15, pady=(12, 8))

        tk.Label(
            top_bar,
            text="🥐 Kasir POS & Katalog Dapur Manis (60 SKU Varian + Multi Add-on)",
            font=(theme.FONT_FAMILY, 13, "bold"),
            bg=theme.BG_CARD,
            fg=theme.PRIMARY
        ).pack(anchor="w")

        tk.Label(
            top_bar,
            text=f"Lokasi Toko: {self.manager.toko_config.get('alamat_toko', 'Surabaya')} | Pilih kue, porsi (Slice/Half/Whole), add-on, & voucher aktif.",
            font=(theme.FONT_FAMILY, 8),
            bg=theme.BG_CARD,
            fg=theme.TEXT_MUTED
        ).pack(anchor="w", pady=(2, 0))

        # Kontainer Utama 2 Kolom
        split = tk.Frame(self, bg=theme.BG_MAIN)
        split.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 12))

        # ======================================================================
        # KOLOM KIRI: KATALOG PRODUK & VARIAN PORSI
        # ======================================================================
        left_box = tk.Frame(split, bg=theme.BG_CARD, highlightthickness=1, highlightbackground=theme.BORDER_COLOR, padx=12, pady=10)
        left_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        filter_row = tk.Frame(left_box, bg=theme.BG_CARD)
        filter_row.pack(fill=tk.X, pady=(0, 6))

        tk.Label(filter_row, text="Kategori:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(side=tk.LEFT, padx=(0, 4))
        self.var_filter = tk.StringVar(value="Semua")
        cb_filter = ttk.Combobox(
            filter_row, textvariable=self.var_filter,
            values=["Semua", "Cake & Tart", "Artisan Pastry", "Donat Empuk", "Cookies & Macaron"],
            state="readonly", width=17
        )
        cb_filter.pack(side=tk.LEFT, padx=(0, 10))
        cb_filter.bind("<<ComboboxSelected>>", lambda e: self.perbarui_katalog_tabel())

        tk.Label(filter_row, text="Cari Kue:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD, fg=theme.TEXT_DARK).pack(side=tk.LEFT, padx=(0, 4))
        self.ent_cari = ttk.Entry(filter_row, width=20)
        self.ent_cari.pack(side=tk.LEFT)
        self.ent_cari.bind("<KeyRelease>", lambda e: self.perbarui_katalog_tabel())

        # Tabel Katalog
        kolom = ("id", "nama", "kategori", "harga_mulai", "stok", "spesifikasi")
        self.tree_katalog = ttk.Treeview(left_box, columns=kolom, show="headings", height=10)
        self.tree_katalog.heading("id", text="ID")
        self.tree_katalog.heading("nama", text="Nama Produk")
        self.tree_katalog.heading("kategori", text="Kategori")
        self.tree_katalog.heading("harga_mulai", text="Mulai Harga")
        self.tree_katalog.heading("stok", text="Total Stok")
        self.tree_katalog.heading("spesifikasi", text="Spesifikasi & Daya Simpan")

        self.tree_katalog.column("id", width=55, anchor="center")
        self.tree_katalog.column("nama", width=165, anchor="w")
        self.tree_katalog.column("kategori", width=115, anchor="w")
        self.tree_katalog.column("harga_mulai", width=90, anchor="center")
        self.tree_katalog.column("stok", width=65, anchor="center")
        self.tree_katalog.column("spesifikasi", width=190, anchor="w")

        self.tree_katalog.pack(fill=tk.BOTH, expand=True, pady=4)
        self.tree_katalog.bind("<<TreeviewSelect>>", self._on_produk_dipilih)

        # Panel Pilihan Varian Porsi, Tulisan Kue & Add-on
        opsi_box = tk.LabelFrame(left_box, text="Opsi Porsi, Tulisan Kue & Multi Add-on", font=(theme.FONT_FAMILY, 8, "bold"),
                                 bg=theme.BG_CARD, fg=theme.PRIMARY, padx=8, pady=6)
        opsi_box.pack(fill=tk.X, pady=(4, 0))

        row1 = tk.Frame(opsi_box, bg=theme.BG_CARD)
        row1.pack(fill=tk.X, pady=2)

        tk.Label(row1, text="Porsi:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).pack(side=tk.LEFT, padx=(0, 4))
        self.var_porsi = tk.StringVar()
        self.cb_porsi = ttk.Combobox(row1, textvariable=self.var_porsi, state="readonly", width=34)
        self.cb_porsi.pack(side=tk.LEFT, padx=(0, 8))

        tk.Label(row1, text="Qty:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).pack(side=tk.LEFT, padx=(0, 4))
        self.spin_qty = tk.Spinbox(row1, from_=1, to=50, width=4)
        self.spin_qty.pack(side=tk.LEFT, padx=(0, 8))

        btn_tambah_cart = tk.Button(
            row1, text="🛒 Tambah ke Keranjang", bg=theme.PRIMARY, fg="white",
            font=(theme.FONT_FAMILY, 8, "bold"), relief="flat", padx=10, pady=4,
            command=self._aksi_tambah_ke_keranjang
        )
        btn_tambah_cart.pack(side=tk.RIGHT)

        row2 = tk.Frame(opsi_box, bg=theme.BG_CARD)
        row2.pack(fill=tk.X, pady=(4, 2))

        tk.Label(row2, text="Tulisan Kue:", font=(theme.FONT_FAMILY, 8), bg=theme.BG_CARD).pack(side=tk.LEFT, padx=(0, 4))
        self.ent_tulisan = ttk.Entry(row2, width=28)
        self.ent_tulisan.pack(side=tk.LEFT, padx=(0, 10))

        btn_addon = tk.Button(
            row2, text="🕯️ Pilih Multi Add-on (0)", bg="#faf4ed", fg=theme.PRIMARY_DARK,
            font=(theme.FONT_FAMILY, 8, "bold"), relief="solid", bd=1, padx=8, pady=2,
            command=self._buka_dialog_addon
        )
        btn_addon.pack(side=tk.LEFT)
        self.btn_addon = btn_addon

        for ad in self.manager.addons:
            self.selected_addons[ad.kode_addon] = tk.BooleanVar(value=False)

        # ======================================================================
        # KOLOM KANAN: KERANJANG BELANJA & CHECKOUT
        # ======================================================================
        right_box = tk.Frame(split, bg=theme.BG_CARD, width=385, highlightthickness=1,
                             highlightbackground=theme.BORDER_COLOR, padx=12, pady=10)
        right_box.pack(side=tk.RIGHT, fill=tk.BOTH)
        right_box.pack_propagate(False)

        tk.Label(right_box, text="🛍️ Keranjang & Checkout Kasir", font=(theme.FONT_FAMILY, 10, "bold"),
                 bg=theme.BG_CARD, fg=theme.PRIMARY_DARK).pack(anchor="w")

        self.txt_cart = tk.Text(right_box, height=5, bg="#faf4ed", fg=theme.TEXT_DARK, font=(theme.FONT_FAMILY, 8), relief="flat", padx=8, pady=6)
        self.txt_cart.pack(fill=tk.X, pady=4)
        self._render_cart_text()

        form_pel = tk.Frame(right_box, bg=theme.BG_CARD)
        form_pel.pack(fill=tk.X, pady=2)

        tk.Label(form_pel, text="Nama Pembeli:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=0, column=0, sticky="w", pady=2)
        self.ent_nama_pel = ttk.Entry(form_pel)
        self.ent_nama_pel.insert(0, "Pelanggan Walk-in")
        self.ent_nama_pel.grid(row=0, column=1, sticky="ew", pady=2)

        tk.Label(form_pel, text="Nomor WA:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=1, column=0, sticky="w", pady=2)
        self.ent_wa = ttk.Entry(form_pel)
        self.ent_wa.insert(0, "081234567890")
        self.ent_wa.grid(row=1, column=1, sticky="ew", pady=2)

        tk.Label(form_pel, text="Tipe Pesanan:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=2, column=0, sticky="w", pady=2)
        self.var_tipe_order = tk.StringVar(value="Pickup (Ambil di Toko)")
        cb_tipe_order = ttk.Combobox(
            form_pel, textvariable=self.var_tipe_order,
            values=["Pickup (Ambil di Toko)", "Delivery (Kurir Toko)", "Custom Event / Katering"],
            state="readonly"
        )
        cb_tipe_order.grid(row=2, column=1, sticky="ew", pady=2)
        cb_tipe_order.bind("<<ComboboxSelected>>", lambda e: self._on_tipe_order_berubah())

        tk.Label(form_pel, text="Tujuan Kirim:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=3, column=0, sticky="w", pady=2)
        self.var_tujuan = tk.StringVar(value="Kampus UNESA Ketintang")
        self.cb_tujuan = ttk.Combobox(form_pel, textvariable=self.var_tujuan, values=self.manager.graph.get_daftar_lokasi()[1:], state="disabled")
        self.cb_tujuan.grid(row=3, column=1, sticky="ew", pady=2)
        self.cb_tujuan.bind("<<ComboboxSelected>>", lambda e: self._update_kalkulasi())

        tk.Label(form_pel, text="Metode Bayar:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=4, column=0, sticky="w", pady=2)
        self.var_bayar = tk.StringVar(value="QRIS")
        cb_bayar = ttk.Combobox(form_pel, textvariable=self.var_bayar, values=["QRIS", "Transfer Bank BCA", "Transfer Bank Mandiri", "COD (Bayar di Tempat)"], state="readonly")
        cb_bayar.grid(row=4, column=1, sticky="ew", pady=2)

        tk.Label(form_pel, text="Voucher Promo:", font=(theme.FONT_FAMILY, 8, "bold"), bg=theme.BG_CARD).grid(row=5, column=0, sticky="w", pady=2)
        self.var_voucher = tk.StringVar(value="TANPA VOUCHER")
        v_opts = ["TANPA VOUCHER"] + [f"{v.kode} - {v.nama_promo} (Sisa: {v.kuota})" for v in self.manager.vouchers if v.status_voucher == "Aktif"]
        self.cb_voucher = ttk.Combobox(form_pel, textvariable=self.var_voucher, values=v_opts, state="readonly")
        self.cb_voucher.grid(row=5, column=1, sticky="ew", pady=2)
        self.cb_voucher.bind("<<ComboboxSelected>>", lambda e: self._update_kalkulasi())

        form_pel.columnconfigure(1, weight=1)

        # Kotak Rincian Pembayaran (Method Overloading)
        box_bayar = tk.Frame(right_box, bg="#f8eee4", padx=10, pady=6, highlightthickness=1, highlightbackground=theme.BORDER_COLOR)
        box_bayar.pack(fill=tk.X, pady=6)

        self.lbl_subtotal = tk.Label(box_bayar, text="Subtotal: Rp 0", font=(theme.FONT_FAMILY, 8), bg="#f8eee4", fg=theme.TEXT_DARK)
        self.lbl_subtotal.pack(anchor="w")

        self.lbl_diskon = tk.Label(box_bayar, text="Diskon Voucher: Rp 0", font=(theme.FONT_FAMILY, 8), bg="#f8eee4", fg=theme.ACCENT_GREEN)
        self.lbl_diskon.pack(anchor="w")

        self.lbl_ongkir = tk.Label(box_bayar, text="Ongkir (fn_hitung_ongkir): Rp 0", font=(theme.FONT_FAMILY, 8), bg="#f8eee4", fg=theme.TEXT_MUTED)
        self.lbl_ongkir.pack(anchor="w")

        self.lbl_total = tk.Label(box_bayar, text="TOTAL BAYAR: Rp 0", font=(theme.FONT_FAMILY, 11, "bold"), bg="#f8eee4", fg=theme.PRIMARY)
        self.lbl_total.pack(anchor="w", pady=(2, 0))

        btn_checkout = tk.Button(
            right_box, text="✨ Proses Transaksi & Cetak Struk", bg=theme.PRIMARY, fg="white",
            font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=10, pady=7,
            command=self._aksi_checkout
        )
        btn_checkout.pack(fill=tk.X, pady=(2, 2))

        btn_kosong = tk.Button(
            right_box, text="Hapus Semua Keranjang", bg="#f1f5f9", fg=theme.TEXT_MUTED,
            font=(theme.FONT_FAMILY, 8), relief="flat", padx=8, pady=3,
            command=self._aksi_kosongkan_keranjang
        )
        btn_kosong.pack(fill=tk.X)

    def perbarui_katalog_tabel(self) -> None:
        for r in self.tree_katalog.get_children():
            self.tree_katalog.delete(r)

        filter_kat = self.var_filter.get()
        keyword = self.ent_cari.get().strip().lower() if hasattr(self, "ent_cari") else ""

        for p in self.manager.katalog:
            if filter_kat != "Semua" and p.kategori != filter_kat:
                continue
            if keyword and keyword not in p.nama_produk.lower():
                continue

            varian_list = p.get_varian_porsi()
            harga_awal = varian_list[0]["harga_jual"] if varian_list else p.hitung_harga_jual()

            self.tree_katalog.insert("", tk.END, values=(
                p.id_produk,
                p.nama_produk,
                p.kategori,
                f"Rp {harga_awal:,.0f}",
                p.get_stok(),
                p.get_tipe_spesifikasi()
            ))

    def _on_produk_dipilih(self, event=None) -> None:
        sel = self.tree_katalog.selection()
        if not sel:
            return
        id_p = self.tree_katalog.item(sel[0], "values")[0]
        prod = self.manager.cari_produk_by_id(id_p)
        if not prod:
            return

        opsi_porsi = []
        for v in prod.get_varian_porsi():
            opsi_porsi.append(f"{v['kode_porsi'].upper()} | {v['nama_porsi']} - Rp {v['harga_jual']:,.0f} (Stok: {v['stok']})")
        self.cb_porsi["values"] = opsi_porsi
        if opsi_porsi:
            self.cb_porsi.current(0)

    def _buka_dialog_addon(self) -> None:
        dialog = tk.Toplevel(self)
        dialog.title("Pilih Multi Add-on Kue - Dapur Manis")
        dialog.geometry("400x360")
        dialog.configure(bg=theme.BG_CARD)
        dialog.grab_set()

        tk.Label(dialog, text="🕯️ Pilih Pelengkap / Add-on Kue", font=(theme.FONT_FAMILY, 10, "bold"),
                 bg=theme.BG_CARD, fg=theme.PRIMARY).pack(pady=(12, 8))

        list_frame = tk.Frame(dialog, bg=theme.BG_CARD, padx=16)
        list_frame.pack(fill=tk.BOTH, expand=True)

        for ad in self.manager.addons:
            if ad.kode_addon not in self.selected_addons:
                self.selected_addons[ad.kode_addon] = tk.BooleanVar(value=False)
            harga_str = "GRATIS" if ad.is_gratis else f"+Rp {ad.harga_addon:,.0f}"
            cb = tk.Checkbutton(
                list_frame,
                text=f"{ad.icon_addon} {ad.nama_addon} ({harga_str})",
                variable=self.selected_addons[ad.kode_addon],
                bg=theme.BG_CARD, fg=theme.TEXT_DARK, font=(theme.FONT_FAMILY, 9), anchor="w"
            )
            cb.pack(fill=tk.X, pady=2)

        def tutup():
            jml = sum(1 for var in self.selected_addons.values() if var.get())
            self.btn_addon.config(text=f"🕯️ Pilih Multi Add-on ({jml})")
            dialog.destroy()

        tk.Button(dialog, text="Simpan Pilihan Add-on", bg=theme.PRIMARY, fg="white",
                  font=(theme.FONT_FAMILY, 9, "bold"), relief="flat", padx=14, pady=6, command=tutup).pack(pady=10)

    def _on_tipe_order_berubah(self) -> None:
        is_delivery = "Delivery" in self.var_tipe_order.get()
        self.cb_tujuan.config(state="readonly" if is_delivery else "disabled")
        self._update_kalkulasi()

    def _aksi_tambah_ke_keranjang(self) -> None:
        sel = self.tree_katalog.selection()
        if not sel:
            messagebox.showwarning("Pilih Produk", "Silakan klik produk pada tabel terlebih dahulu.")
            return

        id_p = self.tree_katalog.item(sel[0], "values")[0]
        prod_obj = self.manager.cari_produk_by_id(id_p)
        if not prod_obj:
            return

        porsi_str = self.var_porsi.get()
        kode_porsi = porsi_str.split(" | ")[0].strip().lower() if " | " in porsi_str else "slice"
        varian_obj = prod_obj.get_varian(kode_porsi)

        harga_unit = float(varian_obj["harga_jual"]) if varian_obj else prod_obj.hitung_harga_jual()
        nama_porsi = varian_obj["nama_porsi"] if varian_obj else "Reguler"
        stok_varian = int(varian_obj["stok"]) if varian_obj else prod_obj.get_stok()

        try:
            qty = int(self.spin_qty.get())
        except Exception:
            qty = 1

        if qty > stok_varian:
            messagebox.showwarning("Stok Kurang", f"Stok varian '{nama_porsi}' hanya tersedia {stok_varian}!")
            return

        addons_dipilih = []
        for ad in self.manager.addons:
            var = self.selected_addons.get(ad.kode_addon)
            if var and var.get():
                addons_dipilih.append(ad.to_dict())
                var.set(False)
        self.btn_addon.config(text="🕯️ Pilih Multi Add-on (0)")

        tulisan = self.ent_tulisan.get().strip()
        self.ent_tulisan.delete(0, tk.END)

        self.cart_items.append({
            "id_produk": id_p,
            "nama": prod_obj.nama_produk,
            "kategori": prod_obj.kategori,
            "kode_porsi": kode_porsi,
            "nama_porsi": nama_porsi,
            "harga": harga_unit,
            "qty": qty,
            "addons": addons_dipilih,
            "tulisan_kue": tulisan
        })

        self._render_cart_text()
        self._update_kalkulasi()

    def _render_cart_text(self) -> None:
        self.txt_cart.delete("1.0", tk.END)
        if not self.cart_items:
            self.txt_cart.insert(tk.END, "Keranjang masih kosong...")
            return

        lines = []
        for it in self.cart_items:
            ad_harga = sum(a["harga_addon"] for a in it["addons"])
            sub = (it["harga"] + ad_harga) * it["qty"]
            line = f"• {it['nama']} [{it['kode_porsi'].upper()}] x{it['qty']} = Rp {sub:,.0f}"
            if it["addons"]:
                ad_names = ", ".join(a["nama_addon"].split(" (")[0] for a in it["addons"])
                line += f"\n  + Add-on: {ad_names}"
            if it["tulisan_kue"]:
                line += f"\n  + Ucapan: \"{it['tulisan_kue']}\""
            lines.append(line)
        self.txt_cart.insert(tk.END, "\n".join(lines))

    def _update_kalkulasi(self) -> None:
        subtotal = sum((it["harga"] + sum(a["harga_addon"] for a in it["addons"])) * it["qty"] for it in self.cart_items)

        v_raw = self.var_voucher.get()
        kode_v = v_raw.split(" - ")[0].strip() if " - " in v_raw else ""

        is_delivery = "Delivery" in self.var_tipe_order.get()
        jarak_km = 0.0
        if is_delivery:
            _, jarak_km, _, _ = self.manager.graph.dijkstra_rute_terdekat("Toko Dapur Manis (Ketintang)", self.var_tujuan.get())

        # Demonstrasi Method Overloading: hitung_kalkulasi_pesanan()
        hasil = self.manager.hitung_kalkulasi_pesanan(subtotal, kode_v, jarak_km)

        self.lbl_subtotal.config(text=f"Subtotal: Rp {hasil['subtotal']:,.0f}")
        self.lbl_diskon.config(text=f"Potongan Voucher: -Rp {hasil['diskon']:,.0f}")
        jarak_txt = f" ({jarak_km:.1f} km)" if is_delivery else ""
        self.lbl_ongkir.config(text=f"Ongkir{jarak_txt}: +Rp {hasil['ongkir']:,.0f}")
        self.lbl_total.config(text=f"TOTAL BAYAR: Rp {hasil['total_akhir']:,.0f}")

    def _aksi_kosongkan_keranjang(self) -> None:
        self.cart_items.clear()
        self._render_cart_text()
        self._update_kalkulasi()

    def _aksi_checkout(self) -> None:
        if not self.cart_items:
            messagebox.showwarning("Keranjang Kosong", "Belum ada kue yang dipilih!")
            return

        nama_pel = self.ent_nama_pel.get().strip() or "Pelanggan Walk-in"
        kontak = self.ent_wa.get().strip() or "-"
        tipe_ord = self.var_tipe_order.get()
        metode_bayar = self.var_bayar.get()

        tgl_str = datetime.now().strftime("%Y%m%d")
        id_order = f"DM-{tgl_str}-{1001 + len(self.manager.riwayat_pesanan)}"

        if "Delivery" in tipe_ord:
            tujuan = self.var_tujuan.get()
            _, jarak_km, _, _ = self.manager.graph.dijkstra_rute_terdekat("Toko Dapur Manis (Ketintang)", tujuan)
            node_info = self.manager.graph.nodes.get(tujuan, {})
            order_obj = PesananDelivery(
                id_order, nama_pel, kontak, tujuan, jarak_km, metode_bayar,
                node_info.get("lat"), node_info.get("lng")
            )
        elif "Custom" in tipe_ord:
            order_obj = PesananCustomCatering(id_order, nama_pel, kontak, "Pesanan Spesial", True, metode_bayar)
        else:
            order_obj = PesananDineInTakeaway(id_order, nama_pel, kontak, metode_bayar)

        for it in self.cart_items:
            order_obj.tambah_item(
                it["id_produk"], it["nama"], it["kategori"], it["harga"], it["qty"],
                it["kode_porsi"], it["nama_porsi"], it["addons"], it["tulisan_kue"]
            )

        v_raw = self.var_voucher.get()
        if " - " in v_raw:
            kode_v = v_raw.split(" - ")[0].strip()
            v_obj = next((v for v in self.manager.vouchers if v.kode == kode_v), None)
            if v_obj:
                kat_list = [it["kategori"] for it in self.cart_items]
                layak, msg_v = v_obj.cek_kelayakan(order_obj.subtotal, kat_list)
                if not layak:
                    messagebox.showwarning("Voucher Tidak Memenuhi Syarat", msg_v)
                    return
                potongan = v_obj.hitung_potongan(order_obj.subtotal, order_obj.ongkos_kirim)
                order_obj.set_voucher(kode_v, potongan)

        order_obj.set_status_proses("Diproses Dapur")

        try:
            self.manager.buat_pesanan_baru(order_obj)
            self.perbarui_katalog_tabel()
            self._aksi_kosongkan_keranjang()

            messagebox.showinfo(
                "Struk Digital Dapur Manis",
                f"🧾 TRANSAKSI BERHASIL DISIMPAN\n"
                f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                f"No. Order : {order_obj.id_pesanan}\n"
                f"Pelanggan : {order_obj.nama_pelanggan}\n"
                f"Layanan   : {order_obj.get_tipe_pesanan()}\n"
                f"Pembayaran: {order_obj.metode_bayar}\n"
                f"Subtotal  : Rp {order_obj.subtotal:,.0f}\n"
                f"Diskon    : -Rp {order_obj.diskon_voucher:,.0f}\n"
                f"Ongkir    : +Rp {order_obj.ongkos_kirim:,.0f}\n"
                f"TOTAL     : Rp {order_obj.hitung_total_akhir():,.0f}\n"
                f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                f"Status: Diproses Dapur (v_antrean_dapur)"
            )

            if self.on_pesanan_selesai:
                self.on_pesanan_selesai()

        except ValueError as ve:
            messagebox.showerror("Gagal Checkout", str(ve))
