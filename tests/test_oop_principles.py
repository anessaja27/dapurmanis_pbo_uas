# ==============================================================================
# File: tests/test_oop_principles.py
# Deskripsi: Unit Testing Komprehensif Pengujian Prinsip OOP, Struktur Data,
# dan Algoritma Aplikasi EcoLogix UNESA.
# ==============================================================================

import unittest
import os
import sys

# Tambahkan path root proyek
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from models.base_armada import Armada
from models.armada_listrik import KendaraanListrik
from models.armada_sepeda import SepedaKargo
from models.armada_truk import TrukDaurUlang
from models.layanan import PermintaanReguler, PermintaanExpress, PermintaanKhususB3
from models.tree_kategori import KategoriLimbahTree, TreeNode
from services.campus_graph import CampusGraph
from services.logistics_manager import LogisticsManager


class TestPrinsipOOP(unittest.TestCase):
    """
    Kelas pengujian unit untuk memverifikasi kepatuhan terhadap rubrik penilaian UAS:
    1. Encapsulation (10%)
    2. Inheritance (10%)
    3. Polymorphism (10%)
    4. Graph & Dijkstra
    5. Tree Kategori
    """

    def setUp(self):
        self.ev = KendaraanListrik("TEST-EV", "Test Mobil Listrik", 300.0, 3000.0, "Pusat Logistik Ketintang", 40.0, 90.0)
        self.sepeda = SepedaKargo("TEST-CB", "Test Sepeda Kargo", 40.0, 1500.0, "Gedung K10 Vokasi (D4 MI)", True, 2000.0)
        self.truk = TrukDaurUlang("TEST-TK", "Test Truk B35", 1500.0, 4500.0, "TPST & Bank Sampah Terpadu", 0.22, True)

    # ==========================================================================
    # 1. ENCAPSULATION TESTING
    # ==========================================================================
    def test_encapsulation_getter_setter_valid(self):
        """Menguji pengambilan dan pengubahan data melalui getter/setter ber-validasi."""
        self.ev.set_kapasitas_maksimal_kg(500.0)
        self.assertEqual(self.ev.get_kapasitas_maksimal_kg(), 500.0)

        self.ev.set_persentase_baterai(75.5)
        self.assertEqual(self.ev.get_persentase_baterai(), 75.5)

    def test_encapsulation_validasi_input_negatif(self):
        """Memastikan setter menolak data tidak valid (Exception handling)."""
        with self.assertRaises(ValueError):
            self.ev.set_kapasitas_maksimal_kg(-50.0)

        with self.assertRaises(ValueError):
            self.ev.set_persentase_baterai(120.0)  # Melebihi 100%

        with self.assertRaises(ValueError):
            self.ev.set_status_operasional("StatusSembarangan")

    def test_encapsulation_private_attribute_protection(self):
        """Memastikan atribut bertanda __ tidak dapat diakses langsung tanpa 'name mangling'."""
        with self.assertRaises(AttributeError):
            _ = self.ev.__kapasitas_maksimal_kg

    # ==========================================================================
    # 2. INHERITANCE TESTING
    # ==========================================================================
    def test_inheritance_hierarchy(self):
        """Memverifikasi relasi hierarki pewarisan kelas turunan dari kelas induk Armada."""
        self.assertIsInstance(self.ev, Armada)
        self.assertIsInstance(self.sepeda, Armada)
        self.assertIsInstance(self.truk, Armada)

    def test_inheritance_layanan(self):
        """Memverifikasi pewarisan kelas layanan logistik."""
        req = PermintaanExpress("REQ-T1", "Dilla", "Gedung K10 Vokasi (D4 MI)", "Gedung Rektorat UNESA", 5.0, "Dokumen", "Arsip")
        self.assertEqual(req.get_tipe_layanan(), "Express Prioritas")
        self.assertEqual(req.status, "Menunggu Dispatch")

    # ==========================================================================
    # 3. POLYMORPHISM TESTING
    # ==========================================================================
    def test_polymorphism_method_overriding_emisi(self):
        """
        Method Overriding: Menghitung emisi menghasilkan nilai berbeda pada objek berbeda
        walaupun memanggil nama metode yang sama.
        """
        jarak = 5.0
        berat = 20.0

        emisi_sepeda = self.sepeda.hitung_emisi_karbon(jarak, berat)
        emisi_ev = self.ev.hitung_emisi_karbon(jarak, berat)
        emisi_truk = self.truk.hitung_emisi_karbon(jarak, berat)

        # Sepeda harus mutlak 0.0 (Zero Emission)
        self.assertEqual(emisi_sepeda, 0.0)
        # EV harus jauh lebih rendah daripada Truk
        self.assertLess(emisi_ev, emisi_truk)
        self.assertGreater(emisi_ev, 0.0)

    def test_polymorphism_method_overriding_biaya(self):
        """Method Overriding: Menghitung biaya operasional dengan rumus unik masing-masing subclass."""
        jarak = 3.0
        berat = 15.0

        biaya_sepeda = self.sepeda.hitung_biaya_operasional(jarak, berat)
        biaya_ev = self.ev.hitung_biaya_operasional(jarak, berat)
        biaya_truk = self.truk.hitung_biaya_operasional(jarak, berat)

        self.assertGreater(biaya_truk, biaya_ev)
        self.assertGreater(biaya_ev, 0.0)

    def test_polymorphism_method_overloading(self):
        """
        Method Overloading: Menguji metode hitung_estimasi() dengan berbagai kombinasi parameter:
        1. Satu parameter (jarak)
        2. Dua parameter (jarak, berat)
        3. Tiga parameter (jarak, berat, armada_id)
        """
        manager = LogisticsManager(data_dir="data_test")
        try:
            # Overload 1: Jarak saja
            est1 = manager.hitung_estimasi(2.5)
            self.assertEqual(est1["tipe_overload"], "Estimasi Standar Kampus Hijau")

            # Overload 2: Jarak & Berat
            est2 = manager.hitung_estimasi(2.5, 50.0)
            self.assertGreater(est2["biaya"], est1["biaya"])

            # Overload 3: Jarak, Berat, & Spesifik Armada
            est3 = manager.hitung_estimasi(2.5, 50.0, "EV-01")
            self.assertEqual(est3["tipe_overload"], "Spesifik Armada Terpilih")
        finally:
            # Cleanup folder data_test
            import shutil
            if os.path.exists("data_test"):
                shutil.rmtree("data_test")

    # ==========================================================================
    # 4. STRUKTUR DATA & ALGORITMA (GRAPH & DIJKSTRA)
    # ==========================================================================
    def test_graph_dijkstra_shortest_path(self):
        """Menguji kebenaran algoritma Dijkstra dalam menemukan jalur optimal."""
        graph = CampusGraph()
        asal = "Pusat Logistik Ketintang"
        tujuan = "TPST & Bank Sampah Terpadu"

        path, jarak = graph.dijkstra_rute_terpendek(asal, tujuan, "Semua")

        self.assertGreater(len(path), 2)
        self.assertEqual(path[0], asal)
        self.assertEqual(path[-1], tujuan)
        self.assertGreater(jarak, 0.0)

    # ==========================================================================
    # 5. STRUKTUR DATA TREE
    # ==========================================================================
    def test_tree_kategori_traversal_and_search(self):
        """Menguji pembentukan pohon taksonomi, Pre-Order Traversal, dan pencarian kategori."""
        tree = KategoriLimbahTree()
        node = tree.cari_detail_kategori("ORG-01")

        self.assertIsNotNone(node)
        self.assertIn("Sisa Makanan", node.nama)

        preorder = tree.root.traverse_preorder()
        self.assertGreater(len(preorder), 5)


if __name__ == "__main__":
    unittest.main()

