# ==============================================================================
# File: services/bakery_manager.py
# Deskripsi: Facade & Controller Utama Sistem Bakery Dapur Manis Enterprise.
# Menerapkan manajemen koleksi objek, Polimorfisme (Method Overloading & Overriding),
# Role Access Control (Admin/Kasir/Baker), serta integrasi db_dapurmanis.sql.
# ==============================================================================

import json
import os
from typing import List, Dict, Any, Optional

from models.base_produk import ProdukBakery
from models.produk_cake import CakeTart
from models.produk_pastry import PastryCroissant
from models.produk_donut import DonatGourmet
from models.produk_cookies import CookiesMacaron
from models.addon import AddonKue
from models.voucher import VoucherPromo
from models.pesanan import Pesanan, PesananDineInTakeaway, PesananDelivery, PesananCustomCatering
from models.tree_resep import ResepBahanTree
from services.delivery_graph import DeliveryGraph
from services.db_loader import DatabaseSQLLoader


class BakeryManager:
    """
    Kelas Controller Utama yang mengelola seluruh operasional Dapur Manis.
    
    Penerapan Konsep OOP:
    1. Encapsulation: Mengisolasi status toko, daftar produk, add-on, antrean pesanan, dan keuangan.
    2. Polymorphism (Method Overloading): Pada metode `hitung_kalkulasi_pesanan()`.
    3. Polymorphism (Method Overriding): Pada kalkulasi harga dan lama simpan produk.
    4. Database Integration: Memuat data riil 20 produk, 60 varian, 8 add-on, 6 voucher,
       pengaturan_toko, dan 55 transaksi dari db_dapurmanis.sql.
    """

    ROLES_TERSEDIA: Dict[str, Dict[str, str]] = {
        "admin_dapur": {"role_name": "Administrator", "hak_akses": "Hak Penuh (POS, Dapur, Stok, Voucher, Keuangan)"},
        "kasir_dapur": {"role_name": "Kasir Toko", "hak_akses": "Katalog, Kasir POS, & Transaksi Pesanan"},
        "baker_dapur": {"role_name": "Baker / Staf Dapur", "hak_akses": "Antrean Dapur (v_antrean_dapur) & Update Stok"}
    }

    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.save_file = os.path.join(self.data_dir, "bakery_state.json")
        self.sql_file = os.path.join(self.data_dir, "db_dapurmanis.sql")

        self.graph = DeliveryGraph()
        self.tree_resep = ResepBahanTree()

        self.katalog: List[ProdukBakery] = []
        self.addons: List[AddonKue] = []
        self.vouchers: List[VoucherPromo] = []
        self.riwayat_pesanan: List[Pesanan] = []
        self.toko_config: Dict[str, Any] = {
            "nama_toko": "Dapur Manis Bakery & Patisserie",
            "alamat_toko": "Jl. Cempaka Manis No. 45, Surabaya",
            "latitude": -7.3114000,
            "longitude": 112.7289000,
            "ongkir_dasar": 5000.0,
            "jarak_dasar_km": 2.0,
            "tarif_per_km": 2500.0
        }
        self.active_user: str = "admin_dapur"

        if os.path.exists(self.sql_file):
            self.muat_dari_sql_db()
        elif os.path.exists(self.save_file):
            self.muat_data_dari_file()
        else:
            self.inisialisasi_data_default()
            self.simpan_data_ke_file()

    def set_active_user(self, username: str) -> None:
        if username in self.ROLES_TERSEDIA:
            self.active_user = username

    def get_active_role_info(self) -> Dict[str, str]:
        info = dict(self.ROLES_TERSEDIA.get(self.active_user, self.ROLES_TERSEDIA["admin_dapur"]))
        info["username"] = self.active_user
        return info

    def muat_dari_sql_db(self) -> None:
        """Memuat seluruh data 20 produk (60 varian), 8 add-on, 6 voucher, dan 55 transaksi dari db_dapurmanis.sql."""
        try:
            loader = DatabaseSQLLoader(self.sql_file)
            katalog, addons, vouchers, pesanan, toko_cfg = loader.load_all_data()
            self.katalog = katalog
            self.addons = addons
            self.vouchers = vouchers
            self.riwayat_pesanan = pesanan
            self.toko_config = toko_cfg
            self.simpan_data_ke_file()
        except Exception as e:
            print(f"Peringatan: Gagal memuat SQL, menggunakan fallback default: {e}")
            if os.path.exists(self.save_file):
                self.muat_data_dari_file()
            else:
                self.inisialisasi_data_default()

    def inisialisasi_data_default(self) -> None:
        """Inisialisasi katalog menu asli Dapur Manis jika file SQL tidak tersedia."""
        self.katalog = [
            CakeTart("DM-01", "Strawberry Shortcake", 18000.0, 55.0, 35, 20, "Whipped Cream", "Kue bolu lembut stroberi.", "shortcake.jpg"),
            PastryCroissant("DM-07", "Golden Butter Croissant", 18000.0, 40.0, 45, 27, 3, "Croissant 27 lipatan French butter.", "croissant.jpg"),
            CookiesMacaron("DM-15", "Choco Chip Soft Cookies", 13000.0, 42.0, 45, "Belgian Choco Chips", True, "Soft cookies chewy renyah.", "cookies.jpg"),
            DonatGourmet("DM-20", "Boston Cream Donut", 11000.0, 38.0, 50, "Dark Chocolate Ganache", "Vanilla Custard Vla", "Donat lembut isi vla custard.", "donat_boston.jpg")
        ]

        self.addons = [
            AddonKue(1, "lilin-std", "Lilin Standard (2 Batang)", "🕯️", 0.0, True, 200),
            AddonKue(2, "lilin-spiral", "Lilin Spiral Metalik Mewah", "🕯️", 5000.0, False, 120),
            AddonKue(5, "topper-hbd", "Topper Akrilik Happy Birthday", "🎂", 10000.0, False, 90),
            AddonKue(6, "kartu-ucapan", "Kartu Ucapan Custom", "💌", 5000.0, False, 250)
        ]

        self.vouchers = [
            VoucherPromo("MANISBARU", "Voucher Pelanggan Baru", "persen", 15.0, 0.0, "Semua", 100, "Aktif"),
            VoucherPromo("PAGIMANIS", "Morning Pastry Treat", "potongan", 15000.0, 50000.0, "Artisan Pastry", 80, "Aktif"),
            VoucherPromo("ULTAHMANIS", "Sweet Birthday Cake", "persen", 25.0, 100000.0, "Cake & Tart", 60, "Aktif"),
            VoucherPromo("DONUT75", "Weekend Donut Party", "potongan", 15000.0, 40000.0, "Donat Empuk", 90, "Aktif"),
            VoucherPromo("FREEONGKIR", "Free Delivery Friday", "ongkir", 10000.0, 80000.0, "Semua", 150, "Aktif")
        ]

        p1 = PesananDineInTakeaway("DM-20260601-1001", "Dilla Angelina Damiri", "081234567095")
        p1.tambah_item("DM-01", "Strawberry Shortcake", "Cake & Tart", 28000.0, 2)
        p1.set_status_proses("Selesai")

        self.riwayat_pesanan = [p1]

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Demonstrasi METHOD OVERLOADING
    # --------------------------------------------------------------------------

    def hitung_kalkulasi_pesanan(self, *args, **kwargs) -> Dict[str, Any]:
        """
        Demonstrasi Polimorfisme: METHOD OVERLOADING.
        
        Mendukung beberapa bentuk pemanggilan fungsi (Overload Signatures):
        - Signature 1: hitung_kalkulasi_pesanan(subtotal: float)
          -> Menghitung total standar tanpa voucher & tanpa pengiriman.
        - Signature 2: hitung_kalkulasi_pesanan(subtotal: float, kode_voucher: str)
          -> Menghitung total dengan verifikasi potongan voucher promo.
        - Signature 3: hitung_kalkulasi_pesanan(subtotal: float, kode_voucher: str, jarak_km: float)
          -> Menghitung total lengkap termasuk potongan voucher dan ongkos kirim
             menggunakan formula Stored Function `fn_hitung_ongkir`.
        """
        if len(args) == 1:
            subtotal = float(args[0])
            kode_voucher = ""
            jarak_km = 0.0
            mode = "Kalkulasi Standar Subtotal"
        elif len(args) == 2:
            subtotal = float(args[0])
            kode_voucher = str(args[1])
            jarak_km = 0.0
            mode = "Kalkulasi dengan Voucher Promo"
        elif len(args) >= 3:
            subtotal = float(args[0])
            kode_voucher = str(args[1])
            jarak_km = float(args[2])
            mode = "Kalkulasi Lengkap (Voucher + Delivery Dijkstra)"
        else:
            subtotal = float(kwargs.get("subtotal", 0.0))
            kode_voucher = kwargs.get("kode_voucher", "")
            jarak_km = float(kwargs.get("jarak_km", 0.0))
            mode = "Kalkulasi Fleksibel Kwargs"

        ongkir = DeliveryGraph.hitung_ongkir(jarak_km) if jarak_km > 0 else 0.0

        potongan = 0.0
        pesan_voucher = "Tanpa Voucher"
        if kode_voucher:
            v_obj = next((v for v in self.vouchers if v.kode.upper() == kode_voucher.upper()), None)
            if v_obj:
                potongan = v_obj.hitung_potongan(subtotal, ongkir)
                pesan_voucher = f"Voucher {v_obj.kode} Aktif (-Rp {potongan:,.0f})"
            else:
                pesan_voucher = "Kode Voucher Tidak Dikenali"

        total_akhir = max(0.0, subtotal - potongan + ongkir)

        return {
            "mode_overloading": mode,
            "subtotal": subtotal,
            "diskon": potongan,
            "ongkir": ongkir,
            "total_akhir": total_akhir,
            "keterangan_voucher": pesan_voucher
        }

    # --------------------------------------------------------------------------
    # Operasi Katalog & Stok (Encapsulation CRUD)
    # --------------------------------------------------------------------------

    def cari_produk_by_id(self, id_produk: str) -> Optional[ProdukBakery]:
        for p in self.katalog:
            if p.id_produk.lower() == id_produk.lower():
                return p
        return None

    def tambah_produk_baru(self, produk: ProdukBakery) -> None:
        if any(p.id_produk == produk.id_produk for p in self.katalog):
            raise ValueError(f"Produk dengan ID {produk.id_produk} sudah terdaftar.")
        self.katalog.append(produk)
        self.simpan_data_ke_file()

    def update_stok_produk(self, id_produk: str, tambah_jumlah: int, kode_porsi: Optional[str] = None) -> None:
        p = self.cari_produk_by_id(id_produk)
        if not p:
            raise ValueError(f"Produk {id_produk} tidak ditemukan.")
        p.tambah_stok(tambah_jumlah, kode_porsi)
        self.simpan_data_ke_file()

    # --------------------------------------------------------------------------
    # Operasi Pesanan (Transaksi & Antrean Dapur)
    # --------------------------------------------------------------------------

    def buat_pesanan_baru(self, pesanan: Pesanan) -> None:
        """Memvalidasi & mengurangi stok varian produk, add-on, dan kuota voucher."""
        for it in pesanan.get_items():
            prod = self.cari_produk_by_id(it["id_produk"])
            if prod:
                prod.kurangi_stok(it["qty"], it.get("kode_porsi"))

            for ad in it.get("addons", []):
                ad_obj = next((a for a in self.addons if a.kode_addon == ad.get("kode_addon")), None)
                if ad_obj and ad_obj.stok_addon >= it["qty"]:
                    ad_obj.kurangi_stok(it["qty"])

        kode_v = pesanan.to_dict().get("kode_voucher", "-")
        if kode_v and kode_v != "-":
            v_obj = next((v for v in self.vouchers if v.kode == kode_v), None)
            if v_obj:
                v_obj.pakai_kuota()

        self.riwayat_pesanan.append(pesanan)
        self.simpan_data_ke_file()

    def ubah_status_pesanan(self, id_pesanan: str, status_baru: str) -> None:
        for p in self.riwayat_pesanan:
            if p.id_pesanan == id_pesanan:
                p.set_status_proses(status_baru)
                self.simpan_data_ke_file()
                return

    # --------------------------------------------------------------------------
    # Ringkasan Finansial & KPI Bakery
    # --------------------------------------------------------------------------

    def hitung_ringkasan_bisnis(self) -> Dict[str, Any]:
        pesanan_sukses = [p for p in self.riwayat_pesanan if p.status_proses == "Selesai"]
        total_pendapatan = sum(p.hitung_total_akhir() for p in pesanan_sukses)
        total_pesanan = len(self.riwayat_pesanan)
        antrean_aktif = sum(
            1 for p in self.riwayat_pesanan
            if p.status_proses in ("Menunggu Konfirmasi", "Diproses Dapur", "Siap Dikirim/Diambil")
        )
        total_sku = sum(len(p.get_varian_porsi()) for p in self.katalog)
        total_stok_gudang = sum(p.get_stok() for p in self.katalog)
        total_kue_terjual = sum(it["qty"] for p in pesanan_sukses for it in p.get_items())

        return {
            "total_pendapatan": total_pendapatan,
            "total_pesanan": total_pesanan,
            "total_sukses": len(pesanan_sukses),
            "antrean_aktif": antrean_aktif,
            "total_sku": total_sku,
            "total_kue_terjual": total_kue_terjual,
            "total_stok_gudang": total_stok_gudang,
            "rata_rata_pesanan": round(total_pendapatan / max(1, len(pesanan_sukses)), 2)
        }

    # --------------------------------------------------------------------------
    # Persistensi Data (JSON File)
    # --------------------------------------------------------------------------

    def simpan_data_ke_file(self) -> None:
        data = {
            "toko_config": self.toko_config,
            "katalog": [p.to_dict() for p in self.katalog],
            "addons": [a.to_dict() for a in self.addons],
            "vouchers": [v.to_dict() for v in self.vouchers],
            "pesanan": [ps.to_dict() for ps in self.riwayat_pesanan]
        }
        with open(self.save_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def muat_data_dari_file(self) -> None:
        try:
            with open(self.save_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            if "toko_config" in data:
                self.toko_config = data["toko_config"]

            self.katalog.clear()
            for it in data.get("katalog", []):
                kat = it.get("kategori", "")
                if "Cake" in kat:
                    obj: ProdukBakery = CakeTart(
                        it["id_produk"], it["nama_produk"], it["hpp"], it.get("margin_persen", 45.0),
                        it.get("stok", 10), it.get("diameter_cm", 18), it.get("tipe_frosting", "Cream Cheese"),
                        it.get("deskripsi", ""), it.get("gambar_file", "shortcake.jpg")
                    )
                elif "Pastry" in kat:
                    obj = PastryCroissant(
                        it["id_produk"], it["nama_produk"], it["hpp"], it.get("margin_persen", 40.0),
                        it.get("stok", 15), it.get("layer_butter", 27), it.get("menit_hangat", 3),
                        it.get("deskripsi", ""), it.get("gambar_file", "croissant.jpg")
                    )
                elif "Cookies" in kat or "Macaron" in kat:
                    obj = CookiesMacaron(
                        it["id_produk"], it["nama_produk"], it["hpp"], it.get("margin_persen", 42.0),
                        it.get("stok", 20), it.get("bahan_utama", "Almond"), it.get("kemasan_jar", True),
                        it.get("deskripsi", ""), it.get("gambar_file", "cookies.jpg")
                    )
                else:
                    obj = DonatGourmet(
                        it["id_produk"], it["nama_produk"], it["hpp"], it.get("margin_persen", 35.0),
                        it.get("stok", 20), it.get("glaze", "Classic Glaze"), it.get("filling", "None"),
                        it.get("deskripsi", ""), it.get("gambar_file", "donat_boston.jpg")
                    )
                if it.get("varian_porsi"):
                    obj.set_varian_porsi(it["varian_porsi"])
                self.katalog.append(obj)

            self.addons.clear()
            for ad in data.get("addons", []):
                self.addons.append(AddonKue(
                    ad["id_addon"], ad["kode_addon"], ad["nama_addon"],
                    ad.get("icon_addon", "🕯️"), ad["harga_addon"], ad["is_gratis"], ad["stok_addon"]
                ))

            self.vouchers.clear()
            for v in data.get("vouchers", []):
                self.vouchers.append(VoucherPromo(
                    v["kode"], v["nama_promo"], v["tipe"], v["nilai"],
                    v.get("min_belanja", 0.0), v.get("kategori_khusus", "Semua"),
                    v.get("kuota", 50), v.get("status_voucher", "Aktif"),
                    v.get("tgl_mulai", "2026-01-01"), v.get("tgl_berakhir", "2027-12-31")
                ))

            self.riwayat_pesanan.clear()
            for ps in data.get("pesanan", []):
                tipe = ps.get("tipe_pesanan", "")
                if "Delivery" in tipe:
                    ord_obj: Pesanan = PesananDelivery(
                        ps["id_pesanan"], ps["nama_pelanggan"], ps["kontak_wa"],
                        ps.get("alamat_tujuan", "Surabaya"), ps.get("jarak_km", 2.0),
                        ps.get("metode_bayar", "QRIS")
                    )
                elif "Custom" in tipe:
                    ord_obj = PesananCustomCatering(ps["id_pesanan"], ps["nama_pelanggan"], ps["kontak_wa"], "Pesta", True)
                else:
                    ord_obj = PesananDineInTakeaway(ps["id_pesanan"], ps["nama_pelanggan"], ps["kontak_wa"], ps.get("metode_bayar", "QRIS"))

                ord_obj.set_status_proses(ps.get("status_proses", "Selesai"))
                ord_obj.set_voucher(ps.get("kode_voucher", "-"), ps.get("diskon_voucher", 0.0))
                for item in ps.get("items", []):
                    ord_obj.tambah_item(
                        item["id_produk"], item["nama"], item["kategori"], item["harga"], item["qty"],
                        item.get("kode_porsi", "slice"), item.get("nama_porsi", "Reguler"),
                        item.get("addons", []), item.get("tulisan_kue", "")
                    )
                self.riwayat_pesanan.append(ord_obj)

        except Exception:
            self.inisialisasi_data_default()
