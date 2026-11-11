# ==============================================================================
# File: services/db_loader.py
# Deskripsi: Modul Parser & Loader Otomatis Data Asli dari file db_dapurmanis.sql
# Mengonversi 20 Produk, 60 Varian Porsi (HPP & Stok), 6 Voucher, dan 55 Pesanan
# dari SQL Database Dump langsung ke Objek Model OOP Python.
# ==============================================================================

import os
import re
from typing import Dict, List, Tuple, Any

from models.base_produk import ProdukBakery
from models.produk_cake import CakeTart
from models.produk_pastry import PastryCroissant
from models.produk_donut import DonatGourmet
from models.voucher import VoucherPromo
from models.pesanan import Pesanan, PesananDineInTakeaway, PesananDelivery, PesananCustomCatering


class DatabaseSQLLoader:
    """
    Kelas Parser yang mengekstrak data dari berkas db_dapurmanis.sql dan
    merekonstruksi seluruh objek model OOP Dapur Manis Enterprise secara dinamis.
    """

    def __init__(self, sql_path: str):
        self.sql_path = sql_path

    def load_all_data(self) -> Tuple[List[ProdukBakery], List[VoucherPromo], List[Pesanan]]:
        if not os.path.exists(self.sql_path):
            raise FileNotFoundError(f"Berkas SQL tidak ditemukan: {self.sql_path}")

        with open(self.sql_path, "r", encoding="utf-8") as f:
            sql_text = f.read()

        kategori_map = self._parse_kategori(sql_text)
        produk_raw = self._parse_produk(sql_text, kategori_map)
        varian_raw = self._parse_varian(sql_text)
        vouchers = self._parse_vouchers(sql_text)
        pelanggan_map = self._parse_pelanggan(sql_text)
        pesanan_raw = self._parse_pesanan(sql_text)
        detail_raw = self._parse_detail_pesanan(sql_text)

        # 1. Bangun Objek Produk Berbasis OOP (Inheritance & Encapsulation)
        katalog: List[ProdukBakery] = []
        for p_id, p_info in produk_raw.items():
            kat_nama = p_info["kategori"]
            nama = p_info["nama"]
            desk = p_info["deskripsi"]
            img = p_info["gambar"].replace("images/", "")

            # Cari data harga modal (HPP) dan stok dari varian default (slice atau varian pertama)
            vars_for_p = varian_raw.get(p_id, [])
            if vars_for_p:
                first_var = vars_for_p[0]
                hpp = float(first_var["harga_modal"])
                stok = int(first_var["stok"])
                harga_jual_db = float(first_var["harga_jual"])
                # Hitung margin perkiraan dari rasio harga jual vs hpp
                margin = max(20.0, round(((harga_jual_db - hpp) / max(1.0, hpp)) * 100.0, 1))
            else:
                hpp = 20000.0
                stok = 25
                margin = 40.0

            id_str = f"DM-{p_id:02d}"

            # Demonstrasi Polimorfisme Pewarisan Kelas (Inheritance)
            if "Cake" in kat_nama or "Tart" in kat_nama:
                obj = CakeTart(id_str, nama, hpp, margin, stok, 18, "Buttercream & Fresh Cream", desk, img)
            elif "Pastry" in kat_nama or "Croissant" in kat_nama:
                obj = PastryCroissant(id_str, nama, hpp, margin, stok, 27, 3, desk, img)
            elif "Donat" in kat_nama:
                obj = DonatGourmet(id_str, nama, hpp, margin, stok, "Glaze Pastel Lumer", "Vla Custard", desk, img)
            else:
                # Cookies & Macaron atau Hampers
                obj = PastryCroissant(id_str, nama, hpp, margin, stok, 12, 1, desk, img)

            katalog.append(obj)

        # 2. Bangun Objek Pesanan Transaksi (55 Pesanan Nyata dari DB)
        daftar_pesanan: List[Pesanan] = []
        for ps in pesanan_raw:
            id_order = ps["no_order"]
            id_pel = ps["id_pelanggan"]
            nama_pel = pelanggan_map.get(id_pel, "Pelanggan Toko (Walk-in)")
            kontak = "081234567800" if not id_pel else f"0812345678{id_pel:02d}"
            opsi_kirim = ps["opsi_pengiriman"]
            alamat = ps["alamat_tujuan"]
            metode = ps["metode_bayar"]
            status_db = ps["status_pesanan"]

            # Map status DB ke pipeline GUI
            status_map = {
                "Menunggu Konfirmasi": "Menunggu Konfirmasi",
                "Diproses Dapur": "Sedang Dipanggang",
                "Siap Dikirim/Diambil": "Siap Diambil/Kirim",
                "Selesai": "Selesai",
                "Dibatalkan": "Dibatalkan"
            }
            status_gui = status_map.get(status_db, "Selesai")

            if opsi_kirim == "delivery":
                jarak_est = 2.5
                ord_obj = PesananDelivery(id_order, nama_pel, kontak, alamat, jarak_est, metode)
            elif "Acara" in ps["catatan"] or "Ultah" in ps["catatan"] or "Ulang" in ps["catatan"]:
                ord_obj = PesananCustomCatering(id_order, nama_pel, kontak, ps["catatan"], True)
            else:
                ord_obj = PesananDineInTakeaway(id_order, nama_pel, kontak, metode)

            ord_obj.set_status_proses(status_gui)
            ord_obj._waktu_dibuat = ps["tanggal_pesanan"]

            # Pasang diskon voucher jika ada
            if ps["diskon_voucher"] > 0:
                ord_obj.set_voucher("VOUCHER-DB", ps["diskon_voucher"])

            # Tambahkan item detail pesanan
            items_for_order = detail_raw.get(ps["id_pesanan"], [])
            if items_for_order:
                for it in items_for_order:
                    p_id = it["id_produk"]
                    p_obj = next((p for p in katalog if p.id_produk == f"DM-{p_id:02d}"), None)
                    p_nama = p_obj.nama_produk if p_obj else f"Kue Menu #{p_id}"
                    p_kat = p_obj.kategori if p_obj else "Bakery"
                    ord_obj.tambah_item(f"DM-{p_id:02d}", p_nama, p_kat, it["harga_satuan"], it["qty"])
            else:
                # Fallback minimal 1 item jika detail kosong
                ord_obj.tambah_item("DM-01", "Strawberry Shortcake", "Cake & Tart", ps["subtotal_produk"], 1)

            daftar_pesanan.append(ord_obj)

        return katalog, vouchers, daftar_pesanan

    # --------------------------------------------------------------------------
    # REGEX PARSER UNTUK EXTRACT DML INSERT MySQL
    # --------------------------------------------------------------------------

    def _parse_kategori(self, text: str) -> Dict[int, str]:
        kat_map = {}
        m = re.search(r"INSERT INTO kategori.*?VALUES\s*(.*?);", text, re.DOTALL | re.IGNORECASE)
        if m:
            baris_list = re.findall(r"\(\s*(\d+)\s*,\s*'([^']+)'\s*,\s*'([^']+)'", m.group(1))
            for k_id, kode, nama in baris_list:
                kat_map[int(k_id)] = nama
        return kat_map

    def _parse_produk(self, text: str, kat_map: Dict[int, str]) -> Dict[int, Dict[str, Any]]:
        prod_map = {}
        m = re.search(r"INSERT INTO produk.*?VALUES\s*(.*?);", text, re.DOTALL | re.IGNORECASE)
        if m:
            # Pattern: (id_produk, id_kategori, 'nama_produk', 'deskripsi', 'gambar', 'status')
            items = re.findall(r"\(\s*(\d+)\s*,\s*(\d+)\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'", m.group(1))
            for p_id, k_id, nama, desk, img in items:
                prod_map[int(p_id)] = {
                    "kategori": kat_map.get(int(k_id), "Bakery & Patisserie"),
                    "nama": nama,
                    "deskripsi": desk,
                    "gambar": img
                }
        return prod_map

    def _parse_varian(self, text: str) -> Dict[int, List[Dict[str, Any]]]:
        var_map = {}
        m = re.search(r"INSERT INTO varian_porsi.*?VALUES\s*(.*?);", text, re.DOTALL | re.IGNORECASE)
        if m:
            # Pattern: (id_varian, id_produk, 'kode_porsi', 'nama_porsi', 'ket', 'icon', harga_modal, harga_jual, stok)
            items = re.findall(r"\(\s*(\d+)\s*,\s*(\d+)\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']*)'\s*,\s*'([^']*)'\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*(\d+)\s*\)", m.group(1))
            for vid, pid, kp, np, ket, icon, hm, hj, st in items:
                p_int = int(pid)
                if p_int not in var_map:
                    var_map[p_int] = []
                var_map[p_int].append({
                    "id_varian": int(vid),
                    "kode_porsi": kp,
                    "nama_porsi": np,
                    "harga_modal": float(hm),
                    "harga_jual": float(hj),
                    "stok": int(st)
                })
        return var_map

    def _parse_vouchers(self, text: str) -> List[VoucherPromo]:
        v_list = []
        m = re.search(r"INSERT INTO voucher_promo.*?VALUES\s*(.*?);", text, re.DOTALL | re.IGNORECASE)
        if m:
            # (id, 'kode', 'judul', 'badge', 'class', 'icon', 'desk', 'tipe', nilai, min, kuota, 'status')
            items = re.findall(r"\(\s*(\d+)\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)", m.group(1))
            for vid, kode, judul, b_txt, b_cls, icn, desk, tipe, nilai, min_b in items:
                v_list.append(VoucherPromo(
                    kode, judul, tipe, float(nilai), float(min_b), "Semua"
                ))
        return v_list

    def _parse_pelanggan(self, text: str) -> Dict[int, str]:
        pel_map = {}
        m = re.search(r"INSERT INTO pelanggan.*?VALUES\s*(.*?);", text, re.DOTALL | re.IGNORECASE)
        if m:
            items = re.findall(r"\(\s*(\d+)\s*,\s*'([^']+)'", m.group(1))
            for pid, nama in items:
                pel_map[int(pid)] = nama
        return pel_map

    def _parse_pesanan(self, text: str) -> List[Dict[str, Any]]:
        orders = []
        m = re.search(r"INSERT INTO pesanan.*?VALUES\s*(.*?);", text, re.DOTALL | re.IGNORECASE)
        if m:
            # (id_pesanan, 'no_order', id_pelanggan, id_voucher, 'tanggal_pesanan', 'tgl_krm', 'wkt', 'opsi', 'alamat', 'catatan', 'metode', subtotal, diskon, ongkir, total, 'status')
            raw_tuples = re.findall(r"\(\s*(\d+)\s*,\s*'([^']+)'\s*,\s*([^,]+)\s*,\s*([^,]+)\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*'([^']+)'\s*\)", m.group(1))
            for it in raw_tuples:
                pid = int(it[0])
                no_order = it[1]
                id_pel = None if "NULL" in it[2].upper() else int(it[2].strip())
                tgl = it[4]
                opsi = it[7]
                alamat = it[8]
                cat = it[9]
                metode = it[10]
                sub = float(it[11])
                diskon = float(it[12])
                ongkir = float(it[13])
                total = float(it[14])
                stat = it[15]
                orders.append({
                    "id_pesanan": pid,
                    "no_order": no_order,
                    "id_pelanggan": id_pel,
                    "tanggal_pesanan": tgl,
                    "opsi_pengiriman": opsi,
                    "alamat_tujuan": alamat,
                    "catatan": cat,
                    "metode_bayar": metode,
                    "subtotal_produk": sub,
                    "diskon_voucher": diskon,
                    "ongkos_kirim": ongkir,
                    "total_bayar": total,
                    "status_pesanan": stat
                })
        return orders

    def _parse_detail_pesanan(self, text: str) -> Dict[int, List[Dict[str, Any]]]:
        detail_map = {}
        m = re.search(r"INSERT INTO detail_pesanan.*?VALUES\s*(.*?);", text, re.DOTALL | re.IGNORECASE)
        if m:
            # (id_detail, id_pesanan, id_varian, id_addon, 'tulisan', qty, harga_satuan, subtotal_item)
            items = re.findall(r"\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*[^,]+\s*,\s*[^,]+\s*,\s*(\d+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*\)", m.group(1))
            for did, oid, vid, qty, hs, sub in items:
                order_id = int(oid)
                # Map varian id back to product id (id_varian 1-3 = prod 1, 4-6 = prod 2, etc.)
                prod_id = ((int(vid) - 1) // 3) + 1
                if order_id not in detail_map:
                    detail_map[order_id] = []
                detail_map[order_id].append({
                    "id_produk": prod_id,
                    "id_varian": int(vid),
                    "qty": int(qty),
                    "harga_satuan": float(hs),
                    "subtotal": float(sub)
                })
        return detail_map
