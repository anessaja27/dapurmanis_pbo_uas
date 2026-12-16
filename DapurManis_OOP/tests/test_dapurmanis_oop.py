# ==============================================================================
# File: tests/test_dapurmanis_oop.py
# Deskripsi: Unit Testing Komprehensif Prinsip OOP, Graph, Tree, Ongkir Haversine,
# Varian Porsi (60 SKU), Add-on, dan DatabaseSQLLoader Dapur Manis.
# ==============================================================================

import unittest
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models.base_produk import ProdukBakery
from models.produk_cake import CakeTart
from models.produk_pastry import PastryCroissant
from models.produk_donut import DonatGourmet
from models.produk_cookies import CookiesMacaron
from models.addon import AddonKue
from models.pesanan import Pesanan, PesananDelivery, PesananDineInTakeaway
from models.tree_resep import ResepBahanTree
from services.delivery_graph import DeliveryGraph
from services.bakery_manager import BakeryManager


class TestDapurManisOOP(unittest.TestCase):
    """
    Rangkaian Pengujian Unit Otomatis untuk Memenuhi Rubrik UAS PBO:
    1. Encapsulation (10%)
    2. Inheritance (10%)
    3. Polymorphism (10%)
    4. Graph & Dijkstra + Haversine / fn_hitung_ongkir
    5. Tree Kategori Resep
    6. Integrasi db_dapurmanis.sql (20 Produk, 60 Varian, 8 Add-on, 6 Voucher, 55 Pesanan)
    """

    def setUp(self):
        self.cake = CakeTart("TEST-CK", "Lotus Cake", 40000.0, 45.0, 10, 18, "Cream Cheese")
        self.pastry = PastryCroissant("TEST-PS", "French Croissant", 12000.0, 40.0, 15, 27, 3)
        self.donut = DonatGourmet("TEST-DN", "Boston Donut", 7000.0, 35.0, 20, "Chocolate", "Vla Vanilla")
        self.cookies = CookiesMacaron("TEST-CM", "Choco Chip Soft Cookies", 13000.0, 42.0, 30, "Belgian Choco", True)

    # ==========================================================================
    # 1. ENCAPSULATION TESTING
    # ==========================================================================
    def test_encapsulation_getter_setter(self):
        """Memverifikasi mutasi data melalui setter ber-validasi."""
        self.cake.set_stok(25)
        self.assertEqual(self.cake.get_stok(), 25)

        self.cake.set_hpp(48000.0)
        self.assertEqual(self.cake.get_hpp(), 48000.0)

        addon = AddonKue(1, "lilin-spiral", "Lilin Spiral", "🕯️", 5000.0, False, 50)
        self.assertEqual(addon.harga_addon, 5000.0)

    def test_encapsulation_validation_errors(self):
        """Memverifikasi exception handling jika input bernilai negatif atau melanggar aturan."""
        with self.assertRaises(ValueError):
            self.cake.set_stok(-5)

        with self.assertRaises(ValueError):
            self.cake.set_hpp(-1000.0)

        with self.assertRaises(ValueError):
            self.cake.kurangi_stok(100)  # Melebihi stok yang ada

    def test_encapsulation_private_attribute_protection(self):
        """Memastikan atribut bertanda __ tidak dapat diakses langsung."""
        with self.assertRaises(AttributeError):
            _ = self.cake.__hpp

    # ==========================================================================
    # 2. INHERITANCE TESTING
    # ==========================================================================
    def test_inheritance_produk_bakery(self):
        """Memverifikasi seluruh subclass mewarisi kelas induk ProdukBakery."""
        self.assertIsInstance(self.cake, ProdukBakery)
        self.assertIsInstance(self.pastry, ProdukBakery)
        self.assertIsInstance(self.donut, ProdukBakery)
        self.assertIsInstance(self.cookies, ProdukBakery)

    def test_inheritance_pesanan_dan_ongkir(self):
        ord_deliv_dekat = PesananDelivery("ORD-T1", "Budi", "081234", "Ketintang", 1.5)
        self.assertIsInstance(ord_deliv_dekat, Pesanan)
        self.assertEqual(ord_deliv_dekat.ongkos_kirim, 5000.0)  # <= 2 km -> Rp 5.000

        ord_deliv_jauh = PesananDelivery("ORD-T2", "Siti", "081235", "Gubeng", 3.4)
        # > 2 km -> 5000 + ceil(1.4) * 2500 = 5000 + 2 * 2500 = 10000
        self.assertEqual(ord_deliv_jauh.ongkos_kirim, 10000.0)

    # ==========================================================================
    # 3. POLYMORPHISM TESTING
    # ==========================================================================
    def test_polymorphism_method_overriding_harga_dan_kedaluwarsa(self):
        """Method Overriding: Setiap kategori kue memiliki rumus harga dan masa simpan berbeda."""
        harga_cake = self.cake.hitung_harga_jual()
        harga_pastry = self.pastry.hitung_harga_jual()
        harga_donut = self.donut.hitung_harga_jual()

        self.assertGreater(harga_cake, harga_pastry)
        self.assertGreater(harga_pastry, harga_donut)

        # Masa kedaluwarsa per kategori
        self.assertEqual(self.cake.hitung_lama_simpan_hari(), 3)
        self.assertEqual(self.pastry.hitung_lama_simpan_hari(), 2)
        self.assertEqual(self.donut.hitung_lama_simpan_hari(), 1)
        self.assertEqual(self.cookies.hitung_lama_simpan_hari(), 14)

    def test_polymorphism_method_overloading(self):
        """
        Method Overloading: Menguji hitung_kalkulasi_pesanan() dengan:
        1. Satu parameter (subtotal)
        2. Dua parameter (subtotal, voucher)
        3. Tiga parameter (subtotal, voucher, jarak_km)
        """
        manager = BakeryManager(data_dir="data_test_dm")
        try:
            k1 = manager.hitung_kalkulasi_pesanan(100000.0)
            self.assertEqual(k1["mode_overloading"], "Kalkulasi Standar Subtotal")
            self.assertEqual(k1["total_akhir"], 100000.0)

            k2 = manager.hitung_kalkulasi_pesanan(100000.0, "MANISBARU")
            self.assertEqual(k2["mode_overloading"], "Kalkulasi dengan Voucher Promo")
            self.assertLess(k2["total_akhir"], 100000.0)

            k3 = manager.hitung_kalkulasi_pesanan(100000.0, "MANISBARU", 4.0)
            self.assertEqual(k3["mode_overloading"], "Kalkulasi Lengkap (Voucher + Delivery Dijkstra)")
            self.assertEqual(k3["ongkir"], 10000.0)
        finally:
            import shutil
            if os.path.exists("data_test_dm"):
                shutil.rmtree("data_test_dm")

    # ==========================================================================
    # 4. STRUKTUR DATA & ALGORITMA (GRAPH DIJKSTRA & HAVERSINE)
    # ==========================================================================
    def test_delivery_graph_dijkstra_and_haversine(self):
        graph = DeliveryGraph()
        asal = "Toko Dapur Manis (Ketintang)"
        tujuan = "Royal Plaza Surabaya"

        path, jarak, menit, ongkir = graph.dijkstra_rute_terdekat(asal, tujuan)
        self.assertGreater(len(path), 1)
        self.assertEqual(path[0], asal)
        self.assertEqual(path[-1], tujuan)
        self.assertGreater(jarak, 0.0)
        self.assertGreaterEqual(ongkir, 5000.0)

        hav = graph.hitung_jarak_haversine(-7.3114, 112.7289, -7.3087, 112.7351)
        self.assertGreater(hav, 0.0)

    # ==========================================================================
    # 5. STRUKTUR DATA TREE (TAKSONOMI RESEP)
    # ==========================================================================
    def test_resep_tree_preorder_traversal(self):
        tree = ResepBahanTree()
        preorder = tree.root.traverse_preorder()
        self.assertGreater(len(preorder), 5)

        node = tree.root.cari_simpul("DRY-01")
        self.assertIsNotNone(node)
        self.assertIn("French Butter", node.nama)

    # ==========================================================================
    # 6. INTEGRASI DATABASE SQL TERBARU (db_dapurmanis.sql)
    # ==========================================================================
    def test_sql_database_integration(self):
        data_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
        manager = BakeryManager(data_dir=data_path)
        self.assertEqual(len(manager.katalog), 20)
        self.assertEqual(len(manager.addons), 8)
        self.assertEqual(len(manager.vouchers), 6)
        self.assertEqual(len(manager.riwayat_pesanan), 55)
        kpi = manager.hitung_ringkasan_bisnis()
        self.assertEqual(kpi["total_sku"], 60)


if __name__ == "__main__":
    unittest.main()
