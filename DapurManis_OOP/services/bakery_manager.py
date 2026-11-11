# ==============================================================================
# File: services/bakery_manager.py
# Deskripsi: Facade & Controller Utama Sistem Bakery Dapur Manis Enterprise.
# Menerapkan manajemen koleksi objek, Polimorfisme (Method Overloading & Overriding),
# serta persistensi data JSON.
# ==============================================================================

import json
import os
from typing import List, Dict, Any, Optional, Tuple

from models.base_produk import ProdukBakery
from models.produk_cake import CakeTart
from models.produk_pastry import PastryCroissant
from models.produk_donut import DonatGourmet
from models.voucher import VoucherPromo
from models.pesanan import Pesanan, PesananDineInTakeaway, PesananDelivery, PesananCustomCatering
from models.tree_resep import ResepBahanTree
from services.delivery_graph import DeliveryGraph
from services.db_loader import DatabaseSQLLoader


class BakeryManager:
    """
    Kelas Controller Utama yang mengelola seluruh operasional Dapur Manis.
    
    Penerapan Konsep OOP:
    1. Encapsulation: Mengisolasi status toko, daftar produk, antrean pesanan, dan keuangan.
    2. Polymorphism (Method Overloading): Pada metode `hitung_kalkulasi_pesanan()`.
    3. Polymorphism (Method Overriding): Pada kalkulasi harga dan lama simpan produk.
    4. Database Integration: Memuat data riil 20 produk, 60 varian, dan 55 transaksi dari db_dapurmanis.sql.
    """

    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.save_file = os.path.join(self.data_dir, "bakery_state.json")
        self.sql_file = os.path.join(self.data_dir, "db_dapurmanis.sql")

        self.graph = DeliveryGraph()
        self.tree_resep = ResepBahanTree()

        self.katalog: List[ProdukBakery] = []
        self.vouchers: List[VoucherPromo] = []
        self.riwayat_pesanan: List[Pesanan] = []

        if os.path.exists(self.sql_file):
            self.muat_dari_sql_db()
        elif os.path.exists(self.save_file):
            self.muat_data_dari_file()
        else:
            self.inisialisasi_data_default()
            self.simpan_data_ke_file()

    def muat_dari_sql_db(self) -> None:
        """Memuat seluruh data 20 produk, 6 voucher, dan 55 transaksi riil dari db_dapurmanis.sql."""
        try:
            loader = DatabaseSQLLoader(self.sql_file)
            katalog, vouchers, pesanan = loader.load_all_data()
            self.katalog = katalog
            self.vouchers = vouchers
            self.riwayat_pesanan = pesanan
            self.simpan_data_ke_file()
        except Exception as e:
            print(f"Peringatan: Gagal memuat SQL, menggunakan fallback default: {e}")
            if os.path.exists(self.save_file):
                self.muat_data_dari_file()
            else:
                self.inisialisasi_data_default()

    def inisialisasi_data_default(self) -> None:
        """Inisialisasi katalog menu asli Dapur Manis dan voucher diskon."""
        # 1. Katalog Produk Bakery (Menggunakan asset gambar nyata Dapur Manis)
        self.katalog = [
            CakeTart("CK-01", "Biscoff Lotus Cheesecake", 45000.0, 50.0, 12, 18, "Biscoff Spread & Cream Cheese", "Cheesecake creamy dipadu biskuit Lotus Biscoff karamel.", "biscoff_cheesecake.jpg"),
            CakeTart("CK-02", "New York Style Cheesecake", 42000.0, 45.0, 15, 20, "Cream Cheese Premium", "Cheesecake klasik khas New York dengan crust gurih.", "cheesecake_ny.jpg"),
            CakeTart("CK-03", "Classic Red Velvet Tart", 40000.0, 45.0, 10, 18, "Ermine & Cream Cheese", "Sponge merah beludru berpadu keju asam manis segar.", "red_velvet.jpg"),
            CakeTart("CK-04", "Italian Tiramisu Cake", 38000.0, 42.0, 14, 18, "Mascarpone & Espresso", "Perpaduan keju mascarpone, espresso Arabika, dan ladyfinger.", "tiramisu.jpg"),
            PastryCroissant("PS-01", "Butter Croissant Prancis", 14000.0, 40.0, 25, 27, 3, "Croissant otentik 27 lipatan mentega Elle & Vire Prancis.", "croissant.jpg"),
            PastryCroissant("PS-02", "Peach Danish Flaky", 16000.0, 40.0, 18, 24, 2, "Pastry renyah dengan isian selai dan buah persik segar.", "peach_danish.jpg"),
            PastryCroissant("PS-03", "Warm Apple Cinnamon Pie", 18000.0, 40.0, 15, 20, 3, "Puff pastry hangat dengan apel Malang manis berkayu manis.", "apple_pie.jpg"),
            DonatGourmet("DN-01", "Boston Cream Donut", 8000.0, 38.0, 30, "Dark Chocolate Ganache", "Vanilla Custard Vla", "Donat lembut dengan lelehan custard vanila dan ganache cokelat.", "donat_boston.jpg"),
            DonatGourmet("DN-02", "Cinnamon Sugar Ring", 6500.0, 35.0, 35, "Cinnamon Spice Sugar", "Tanpa Isian", "Donat klasik tabur kayu manis aromatik khas bakery.", "donat_cinnamon.jpg"),
            DonatGourmet("DN-03", "Pastel Rainbow Donut", 7500.0, 38.0, 25, "White Glaze & Sprinkles", "Strawberry Jam", "Donat warna-warni ceria dengan isian selai stroberi manis.", "donat_pastel.jpg")
        ]

        # 2. Vouchers Resmi Dapur Manis
        self.vouchers = [
            VoucherPromo("MANISBARU", "Diskon 15% Pelanggan Baru", "persen", 15.0, 0.0, "Semua"),
            VoucherPromo("PAGIMANIS", "Hemat Rp 15.000 Pastry Lover", "potongan_tetap", 15000.0, 35000.0, "Pastry & Croissant"),
            VoucherPromo("ULTAHMANIS", "Diskon Spesial Cake 20%", "persen", 20.0, 60000.0, "Cake & Tart"),
            VoucherPromo("DONUT75", "Paket Manis Hemat Rp 10.000", "potongan_tetap", 10000.0, 30000.0, "Donat Gourmet"),
            VoucherPromo("FREEONGKIR", "Gratis Ongkir Kurir Toko", "gratis_ongkir", 100.0, 50000.0, "Semua")
        ]

        # 3. Pesanan Sampel Awal
        p1 = PesananDineInTakeaway("ORD-101", "Dilla Angelina Damiri", "081234567095")
        p1.tambah_item("CK-01", "Biscoff Lotus Cheesecake", "Cake & Tart", 75000.0, 1)
        p1.set_voucher("MANISBARU", 11250.0)
        p1.set_status_proses("Selesai")

        p2 = PesananDelivery("ORD-102", "Rafael Maulana", "081234567111", "Kampus UNESA Ketintang", 0.8)
        p2.tambah_item("PS-01", "Butter Croissant Prancis", "Pastry & Croissant", 26000.0, 2)
        p2.set_status_proses("Sedang Dipanggang")

        self.riwayat_pesanan = [p1, p2]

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
          -> Menghitung total lengkap termasuk potongan voucher dan ongkos kirim kurir.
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

        # Hitung ongkir
        ongkir = round(jarak_km * 2500.0, 0) if jarak_km > 0 else 0.0

        # Cari voucher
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

    def update_stok_produk(self, id_produk: str, tambah_jumlah: int) -> None:
        p = self.cari_produk_by_id(id_produk)
        if not p:
            raise ValueError(f"Produk {id_produk} tidak ditemukan.")
        p.tambah_stok(tambah_jumlah)
        self.simpan_data_ke_file()

    # --------------------------------------------------------------------------
    # Operasi Pesanan (Transaksi & Antrean Dapur)
    # --------------------------------------------------------------------------

    def buat_pesanan_baru(self, pesanan: Pesanan) -> None:
        # Kurangi stok untuk tiap item
        for it in pesanan.get_items():
            prod = self.cari_produk_by_id(it["id_produk"])
            if prod:
                prod.kurangi_stok(it["qty"])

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
        total_pendapatan = sum(p.hitung_total_akhir() for p in self.riwayat_pesanan if p.status_proses == "Selesai")
        total_pesanan = len(self.riwayat_pesanan)
        total_kue_terjual = sum(p.total_terjual for p in self.katalog)
        total_stok_gudang = sum(p.stok for p in self.katalog)

        return {
            "total_pendapatan": total_pendapatan,
            "total_pesanan": total_pesanan,
            "total_kue_terjual": total_kue_terjual,
            "total_stok_gudang": total_stok_gudang,
            "rata_rata_pesanan": round(total_pendapatan / max(1, total_pesanan), 2)
        }

    # --------------------------------------------------------------------------
    # Persistensi Data (JSON File)
    # --------------------------------------------------------------------------

    def simpan_data_ke_file(self) -> None:
        data = {
            "katalog": [p.to_dict() for p in self.katalog],
            "vouchers": [v.to_dict() for v in self.vouchers],
            "pesanan": [ps.to_dict() for ps in self.riwayat_pesanan]
        }
        with open(self.save_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def muat_data_dari_file(self) -> None:
        try:
            with open(self.save_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            self.katalog.clear()
            for it in data.get("katalog", []):
                kat = it.get("kategori", "")
                if "Cake" in kat:
                    obj = CakeTart(it["id_produk"], it["nama_produk"], it["hpp"], it.get("margin_persen", 45.0),
                                   it.get("stok", 10), it.get("diameter_cm", 18), it.get("tipe_frosting", "Cream Cheese"),
                                   it.get("deskripsi", ""), it.get("gambar_file", "shortcake.jpg"))
                elif "Pastry" in kat:
                    obj = PastryCroissant(it["id_produk"], it["nama_produk"], it["hpp"], it.get("margin_persen", 40.0),
                                          it.get("stok", 15), it.get("layer_butter", 27), it.get("menit_hangat", 3),
                                          it.get("deskripsi", ""), it.get("gambar_file", "croissant.jpg"))
                else:
                    obj = DonatGourmet(it["id_produk"], it["nama_produk"], it["hpp"], it.get("margin_persen", 35.0),
                                       it.get("stok", 20), it.get("glaze", "Classic Glaze"), it.get("filling", "None"),
                                       it.get("deskripsi", ""), it.get("gambar_file", "donat_boston.jpg"))
                self.katalog.append(obj)

            self.vouchers.clear()
            for v in data.get("vouchers", []):
                self.vouchers.append(VoucherPromo(v["kode"], v["nama_promo"], v["tipe"], v["nilai"], v.get("min_belanja", 0.0), v.get("kategori_khusus", "Semua")))

            self.riwayat_pesanan.clear()
            for ps in data.get("pesanan", []):
                tipe = ps.get("tipe_pesanan", "")
                if "Delivery" in tipe:
                    ord_obj = PesananDelivery(ps["id_pesanan"], ps["nama_pelanggan"], ps["kontak_wa"], ps.get("alamat_tujuan", "Surabaya"), 2.0, ps.get("metode_bayar", "QRIS"))
                elif "Custom" in tipe:
                    ord_obj = PesananCustomCatering(ps["id_pesanan"], ps["nama_pelanggan"], ps["kontak_wa"], "Pesta", True)
                else:
                    ord_obj = PesananDineInTakeaway(ps["id_pesanan"], ps["nama_pelanggan"], ps["kontak_wa"], ps.get("metode_bayar", "QRIS"))

                ord_obj.set_status_proses(ps.get("status_proses", "Selesai"))
                ord_obj.set_voucher(ps.get("kode_voucher", "-"), ps.get("diskon_voucher", 0.0))
                for item in ps.get("items", []):
                    ord_obj.tambah_item(item["id_produk"], item["nama"], item["kategori"], item["harga"], item["qty"])
                self.riwayat_pesanan.append(ord_obj)

        except Exception:
            self.inisialisasi_data_default()

