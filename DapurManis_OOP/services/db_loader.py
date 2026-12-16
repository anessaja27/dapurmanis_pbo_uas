# ==============================================================================
# File: services/db_loader.py
# Deskripsi: Modul Parser & Loader Otomatis Data Asli dari file db_dapurmanis.sql
# Mengonversi 20 Produk, 60 Varian Porsi (Slice/Half/Whole), 8 Add-on Kue,
# 6 Voucher Promo, Pengaturan Toko, dan 55 Pesanan ke Objek Model OOP Python.
# ==============================================================================

import os
import re
from typing import Dict, List, Tuple, Any

from models.base_produk import ProdukBakery
from models.produk_cake import CakeTart
from models.produk_pastry import PastryCroissant
from models.produk_donut import DonatGourmet
from models.produk_cookies import CookiesMacaron
from models.addon import AddonKue
from models.voucher import VoucherPromo
from models.pesanan import Pesanan, PesananDineInTakeaway, PesananDelivery, PesananCustomCatering


class DatabaseSQLLoader:
    """
    Kelas Parser yang mengekstrak data dari berkas db_dapurmanis.sql dan
    merekonstruksi seluruh objek model OOP Dapur Manis Enterprise secara dinamis.
    """

    def __init__(self, sql_path: str):
        self.sql_path = sql_path

    def load_all_data(self) -> Tuple[List[ProdukBakery], List[AddonKue], List[VoucherPromo], List[Pesanan], Dict[str, Any]]:
        if not os.path.exists(self.sql_path):
            raise FileNotFoundError(f"Berkas SQL tidak ditemukan: {self.sql_path}")

        with open(self.sql_path, "r", encoding="utf-8") as f:
            sql_text = f.read()

        kategori_map = self._parse_kategori(sql_text)
        produk_raw = self._parse_produk(sql_text, kategori_map)
        varian_raw = self._parse_varian(sql_text)
        addons = self._parse_addons(sql_text)
        vouchers = self._parse_vouchers(sql_text)
        pelanggan_map = self._parse_pelanggan(sql_text)
        pesanan_raw = self._parse_pesanan(sql_text)
        detail_raw = self._parse_detail_pesanan(sql_text)
        toko_config = self._parse_pengaturan_toko(sql_text)

        # 1. Bangun Objek Produk Berbasis OOP (Inheritance, Encapsulation, & 60 Varian Porsi)
        katalog: List[ProdukBakery] = []
        for p_id, p_info in produk_raw.items():
            kat_nama = p_info["kategori"]
            nama = p_info["nama"]
            desk = p_info["deskripsi"]
            img = p_info["gambar"].replace("images/", "")

            vars_for_p = varian_raw.get(p_id, [])
            if vars_for_p:
                first_var = vars_for_p[0]
                hpp = float(first_var["harga_modal"])
                stok = int(first_var["stok"])
                harga_jual_db = float(first_var["harga_jual"])
                margin = max(20.0, round(((harga_jual_db - hpp) / max(1.0, hpp)) * 100.0, 1))
            else:
                hpp = 20000.0
                stok = 25
                margin = 40.0

            id_str = f"DM-{p_id:02d}"

            if "Cake" in kat_nama or "Tart" in kat_nama:
                obj: ProdukBakery = CakeTart(id_str, nama, hpp, margin, stok, 20, "Buttercream & Fresh Cream", desk, img)
            elif "Pastry" in kat_nama or "Croissant" in kat_nama:
                obj = PastryCroissant(id_str, nama, hpp, margin, stok, 27, 3, desk, img)
            elif "Donat" in kat_nama:
                obj = DonatGourmet(id_str, nama, hpp, margin, stok, "Glaze Pastel Lumer", "Vla Custard", desk, img)
            else:
                obj = CookiesMacaron(id_str, nama, hpp, margin, stok, "California Almond & Belgian Choco", True, desk, img)

            if vars_for_p:
                obj.set_varian_porsi(vars_for_p)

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

            if opsi_kirim == "delivery":
                jarak_est = ps["jarak_km"] if ps["jarak_km"] is not None else (3.5 if ps["ongkos_kirim"] > 5000 else 1.8)
                ord_obj: Pesanan = PesananDelivery(
                    id_order, nama_pel, kontak, alamat, jarak_est, metode,
                    ps["latitude_tujuan"], ps["longitude_tujuan"]
                )
                ord_obj.set_ongkos_kirim(ps["ongkos_kirim"])
            elif "Acara" in ps["catatan"] or "Ultah" in ps["catatan"] or "Ulang" in ps["catatan"]:
                ord_obj = PesananCustomCatering(id_order, nama_pel, kontak, ps["catatan"], True, metode)
            else:
                ord_obj = PesananDineInTakeaway(id_order, nama_pel, kontak, metode)

            ord_obj.set_status_proses(status_db)
            ord_obj._waktu_dibuat = ps["tanggal_pesanan"]
            ord_obj._tanggal_kirim = ps["tanggal_kirim"]
            ord_obj._waktu_kirim = ps["waktu_kirim"]
            ord_obj._catatan_pesanan = ps["catatan"]

            if ps["diskon_voucher"] > 0:
                ord_obj.set_voucher("VOUCHER-DB", ps["diskon_voucher"])

            items_for_order = detail_raw.get(ps["id_pesanan"], [])
            if items_for_order:
                for it in items_for_order:
                    p_id = it["id_produk"]
                    p_obj = next((p for p in katalog if p.id_produk == f"DM-{p_id:02d}"), None)
                    p_nama = p_obj.nama_produk if p_obj else f"Kue Menu #{p_id}"
                    p_kat = p_obj.kategori if p_obj else "Bakery"
                    ord_obj.tambah_item(
                        f"DM-{p_id:02d}", p_nama, p_kat, it["harga_satuan"], it["qty"],
                        tulisan_kue=it.get("tulisan_kue", "")
                    )
            else:
                ord_obj.tambah_item("DM-01", "Strawberry Shortcake", "Cake & Tart", ps["subtotal_produk"], 1)

            daftar_pesanan.append(ord_obj)

        return katalog, addons, vouchers, daftar_pesanan, toko_config

    # --------------------------------------------------------------------------
    # REGEX PARSER UNTUK EXTRACT DML INSERT MySQL
    # --------------------------------------------------------------------------

    def _parse_pengaturan_toko(self, text: str) -> Dict[str, Any]:
        default_cfg = {
            "nama_toko": "Dapur Manis Bakery & Patisserie",
            "alamat_toko": "Jl. Cempaka Manis No. 45, Surabaya",
            "latitude": -7.3114000,
            "longitude": 112.7289000,
            "ongkir_dasar": 5000.0,
            "jarak_dasar_km": 2.0,
            "tarif_per_km": 2500.0
        }
        m = re.search(r"INSERT INTO pengaturan_toko.*?VALUES\s*\(\s*1\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*([0-9.-]+)\s*,\s*([0-9.-]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*\)", text, re.DOTALL | re.IGNORECASE)
        if m:
            return {
                "nama_toko": m.group(1),
                "alamat_toko": m.group(2),
                "latitude": float(m.group(3)),
                "longitude": float(m.group(4)),
                "ongkir_dasar": float(m.group(5)),
                "jarak_dasar_km": float(m.group(6)),
                "tarif_per_km": float(m.group(7))
            }
        return default_cfg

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
        var_map: Dict[int, List[Dict[str, Any]]] = {}
        m = re.search(r"INSERT INTO varian_porsi.*?VALUES\s*(.*?);", text, re.DOTALL | re.IGNORECASE)
        if m:
            items = re.findall(r"\(\s*(\d+)\s*,\s*(\d+)\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']*)'\s*,\s*'([^']*)'\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*(\d+)\s*\)", m.group(1))
            for vid, pid, kp, np, ket, icon, hm, hj, st in items:
                p_int = int(pid)
                if p_int not in var_map:
                    var_map[p_int] = []
                var_map[p_int].append({
                    "id_varian": int(vid),
                    "kode_porsi": kp,
                    "nama_porsi": np,
                    "keterangan_porsi": ket,
                    "icon_porsi": icon,
                    "harga_modal": float(hm),
                    "harga_jual": float(hj),
                    "stok": int(st)
                })
        return var_map

    def _parse_addons(self, text: str) -> List[AddonKue]:
        addon_list: List[AddonKue] = []
        m = re.search(r"INSERT INTO addon_kue.*?VALUES\s*(.*?);", text, re.DOTALL | re.IGNORECASE)
        if m:
            items = re.findall(r"\(\s*(\d+)\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']*)'\s*,\s*([0-9.]+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)", m.group(1))
            for aid, kode, nama, icon, harga, is_gr, stok in items:
                addon_list.append(AddonKue(
                    int(aid), kode, nama, icon, float(harga), bool(int(is_gr)), int(stok)
                ))
        return addon_list

    def _parse_vouchers(self, text: str) -> List[VoucherPromo]:
        v_list = []
        m = re.search(r"INSERT INTO voucher_promo.*?VALUES\s*(.*?);", text, re.DOTALL | re.IGNORECASE)
        if m:
            items = re.findall(r"\(\s*(\d+)\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*(\d+)\s*,\s*'([^']+)'\s*\)", m.group(1))
            for vid, kode, judul, b_txt, b_cls, icn, desk, tipe, nilai, min_b, kuota, status in items:
                v_list.append(VoucherPromo(
                    kode, judul, tipe, float(nilai), float(min_b), "Semua",
                    kuota=int(kuota), status_voucher=status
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
            # Mendukung 16 kolom (versi lama) atau 19 kolom (dengan latitude_tujuan, longitude_tujuan, jarak_km)
            raw_tuples_19 = re.findall(
                r"\(\s*(\d+)\s*,\s*'([^']+)'\s*,\s*([^,]+)\s*,\s*([^,]+)\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*([^,]+)\s*,\s*([^,]+)\s*,\s*([^,]+)\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*'([^']+)'\s*\)",
                m.group(1)
            )
            if raw_tuples_19:
                for it in raw_tuples_19:
                    orders.append({
                        "id_pesanan": int(it[0]),
                        "no_order": it[1],
                        "id_pelanggan": None if "NULL" in it[2].upper() else int(it[2].strip()),
                        "tanggal_pesanan": it[4],
                        "tanggal_kirim": it[5],
                        "waktu_kirim": it[6],
                        "opsi_pengiriman": it[7],
                        "alamat_tujuan": it[8],
                        "latitude_tujuan": None if "NULL" in it[9].upper() else float(it[9]),
                        "longitude_tujuan": None if "NULL" in it[10].upper() else float(it[10]),
                        "jarak_km": None if "NULL" in it[11].upper() else float(it[11]),
                        "catatan": it[12],
                        "metode_bayar": it[13],
                        "subtotal_produk": float(it[14]),
                        "diskon_voucher": float(it[15]),
                        "ongkos_kirim": float(it[16]),
                        "total_bayar": float(it[17]),
                        "status_pesanan": it[18]
                    })
            else:
                raw_tuples_16 = re.findall(
                    r"\(\s*(\d+)\s*,\s*'([^']+)'\s*,\s*([^,]+)\s*,\s*([^,]+)\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*'([^']+)'\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*'([^']+)'\s*\)",
                    m.group(1)
                )
                for it in raw_tuples_16:
                    orders.append({
                        "id_pesanan": int(it[0]),
                        "no_order": it[1],
                        "id_pelanggan": None if "NULL" in it[2].upper() else int(it[2].strip()),
                        "tanggal_pesanan": it[4],
                        "tanggal_kirim": it[5],
                        "waktu_kirim": it[6],
                        "opsi_pengiriman": it[7],
                        "alamat_tujuan": it[8],
                        "latitude_tujuan": None,
                        "longitude_tujuan": None,
                        "jarak_km": None,
                        "catatan": it[9],
                        "metode_bayar": it[10],
                        "subtotal_produk": float(it[11]),
                        "diskon_voucher": float(it[12]),
                        "ongkos_kirim": float(it[13]),
                        "total_bayar": float(it[14]),
                        "status_pesanan": it[15]
                    })
        return orders

    def _parse_detail_pesanan(self, text: str) -> Dict[int, List[Dict[str, Any]]]:
        detail_map: Dict[int, List[Dict[str, Any]]] = {}
        m = re.search(r"INSERT INTO detail_pesanan.*?VALUES\s*(.*?);", text, re.DOTALL | re.IGNORECASE)
        if m:
            items = re.findall(r"\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*[^,]+\s*,\s*([^,]+)\s*,\s*(\d+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*\)", m.group(1))
            for did, oid, vid, tulisan, qty, hs, sub in items:
                order_id = int(oid)
                prod_id = ((int(vid) - 1) // 3) + 1
                tulisan_clean = "" if "NULL" in tulisan.upper() else tulisan.strip().strip("'")
                if order_id not in detail_map:
                    detail_map[order_id] = []
                detail_map[order_id].append({
                    "id_produk": prod_id,
                    "id_varian": int(vid),
                    "tulisan_kue": tulisan_clean,
                    "qty": int(qty),
                    "harga_satuan": float(hs),
                    "subtotal": float(sub)
                })
        return detail_map
