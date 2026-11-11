# ==============================================================================
# File: services/logistics_manager.py
# Deskripsi: Controller / Facade Pengelolaan Seluruh Operasional Logistik Kampus.
# Mengimplementasikan prinsip OOP, manajemen koleksi, persistensi data JSON,
# serta demonstrasi METHOD OVERLOADING.
# ==============================================================================

import json
import os
from typing import List, Dict, Any, Optional, Tuple

from models.base_armada import Armada
from models.armada_listrik import KendaraanListrik
from models.armada_sepeda import SepedaKargo
from models.armada_truk import TrukDaurUlang
from models.layanan import PermintaanLayanan, PermintaanReguler, PermintaanExpress, PermintaanKhususB3
from models.operator import OperatorLogistik
from models.tree_kategori import KategoriLimbahTree
from services.campus_graph import CampusGraph


class LogisticsManager:
    """
    Kelas Controller Utama (Facade Pattern) yang mengorkestrasi seluruh model bisnis.
    
    Penerapan Konsep OOP:
    1. Encapsulation: Seluruh daftar armada, permintaan layanan, dan data operator
       diisolasi di dalam kelas controller ini.
    2. Polymorphism (Method Overloading):
       - Demonstrasi metode overloading pada `hitung_estimasi()` dan `dispatch_tugas()`.
    3. Polymorphism (Method Overriding):
       - Menjalankan polimorfisme pada pemanggilan `hitung_biaya_operasional()`
         dan `hitung_emisi_karbon()` di runtime tanpa mempedulikan kelas konkret objek.
    """

    EMISI_STANDAR_KONVENSIONAL_PER_KM: float = 0.265  # kg CO2/km (Mobil bensin biasa)

    def __init__(self, data_dir: str = "data"):
        self.data_dir = data_dir
        os.makedirs(self.data_dir, exist_ok=True)
        self.save_file_path = os.path.join(self.data_dir, "saved_state.json")

        self.graph = CampusGraph()
        self.tree_kategori = KategoriLimbahTree()

        self.daftar_armada: List[Armada] = []
        self.daftar_layanan: List[PermintaanLayanan] = []
        self.daftar_operator: List[OperatorLogistik] = []

        # Muat data persisten jika ada, atau buat data awal jika baru
        if os.path.exists(self.save_file_path):
            self.muat_data_dari_file()
        else:
            self.inisialisasi_data_awal()
            self.simpan_data_ke_file()

    def inisialisasi_data_awal(self) -> None:
        """Menyiapkan data bibit awal (seed data) armada kampus UNESA."""
        # 1. Armada awal
        self.daftar_armada = [
            KendaraanListrik("EV-01", "UNESA Eco-Van 1", 350.0, 3000.0, "Pusat Logistik Ketintang", 45.0, 95.0),
            KendaraanListrik("EV-02", "UNESA Eco-Van 2", 400.0, 3000.0, "Gedung Rektorat UNESA", 50.0, 80.0),
            SepedaKargo("CB-01", "Sepeda Kargo Vokasi", 45.0, 1500.0, "Gedung K10 Vokasi (D4 MI)", True, 2000.0),
            SepedaKargo("CB-02", "Sepeda Kargo Asrama", 35.0, 1500.0, "Asrama Mahasiswa", False, 2000.0),
            TrukDaurUlang("TK-01", "Truk Daur Ulang TPST", 1500.0, 4500.0, "TPST & Bank Sampah Terpadu", 0.22, True)
        ]

        # 2. Operator / Driver Mahasiswa
        self.daftar_operator = [
            OperatorLogistik("OP-01", "Dilla Angelina Damiri", "25091397095", "081234567095", "Van Listrik & Sepeda"),
            OperatorLogistik("OP-02", "Rafael Maulana", "25091397111", "081234567111", "Sepeda Kargo"),
            OperatorLogistik("OP-03", "Andrasena Nugraha", "25091397129", "081234567129", "Truk Daur Ulang & EV"),
            OperatorLogistik("OP-04", "Budi Santoso (Driver Kampus)", "19880521", "081234567890", "Semua")
        ]
        # Beri reputasi awal
        self.daftar_operator[0].catat_trip_berhasil(4.2, 5.0)
        self.daftar_operator[1].catat_trip_berhasil(2.8, 4.9)
        self.daftar_operator[2].catat_trip_berhasil(6.5, 5.0)

        # 3. Permintaan Layanan Awal
        p1 = PermintaanReguler("REQ-101", "Laboratorium D4 MI", "Gedung K10 Vokasi (D4 MI)", 
                               "TPST & Bank Sampah Terpadu", 18.5, "Kardus Modul Kuliah & Kertas Arsip", "Kertas HVS & Kardus Arsip Fakultas")
        p2 = PermintaanExpress("REQ-102", "Bagian Akademik Rektorat", "Gedung Rektorat UNESA", 
                               "Gedung K10 Vokasi (D4 MI)", 5.0, "Dokumen Berita Acara Ujian UAS", "Dokumen Penting", garansi_menit=15)
        p3 = PermintaanKhususB3("REQ-103", "Teknisi Lab Komputer", "Gedung K10 Vokasi (D4 MI)", 
                                "TPST & Bank Sampah Terpadu", 32.0, "Komponen Motherboard & Kabel Rusak", "E-Waste Komputer & Kabel Lab MI", "Tinggi")

        self.daftar_layanan = [p1, p2, p3]

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Demonstrasi METHOD OVERLOADING
    # --------------------------------------------------------------------------

    def hitung_estimasi(self, *args, **kwargs) -> Dict[str, Any]:
        """
        Demonstrasi Polimorfisme: METHOD OVERLOADING.
        
        Mendukung beberapa bentuk pemanggilan fungsi (Overload Signature):
        - Signature 1: hitung_estimasi(jarak_km: float)
          -> Menghitung estimasi rata-rata global semua armada.
        - Signature 2: hitung_estimasi(jarak_km: float, berat_kg: float)
          -> Menghitung estimasi biaya dasar dan emisi rata-rata berbobot.
        - Signature 3: hitung_estimasi(jarak_km: float, berat_kg: float, armada_id: str)
          -> Menghitung estimasi spesifik berbasis armada konkret tertentu.
        """
        # Parsing parameter fleksibel berbasis overloading
        if len(args) == 1:
            jarak_km = float(args[0])
            berat_kg = 10.0
            armada_target = None
        elif len(args) == 2:
            jarak_km = float(args[0])
            berat_kg = float(args[1])
            armada_target = None
        elif len(args) >= 3:
            jarak_km = float(args[0])
            berat_kg = float(args[1])
            armada_target = self.cari_armada_by_id(str(args[2]))
        else:
            jarak_km = float(kwargs.get("jarak_km", 1.0))
            berat_kg = float(kwargs.get("berat_kg", 10.0))
            armada_id = kwargs.get("armada_id", None)
            armada_target = self.cari_armada_by_id(armada_id) if armada_id else None

        if armada_target:
            # Overloaded Case 3: Spesifik armada
            biaya = armada_target.hitung_biaya_operasional(jarak_km, berat_kg)
            emisi = armada_target.hitung_emisi_karbon(jarak_km, berat_kg)
            kecepatan = armada_target.estimasi_kecepatan_rata_rata()
            waktu_menit = (jarak_km / kecepatan) * 60.0
            return {
                "tipe_overload": "Spesifik Armada Terpilih",
                "armada": armada_target.nama_kendaraan,
                "biaya": biaya,
                "emisi_co2_kg": emisi,
                "waktu_menit": round(waktu_menit, 1),
                "karbon_dihemat_kg": round(max(0.0, (jarak_km * self.EMISI_STANDAR_KONVENSIONAL_PER_KM) - emisi), 3)
            }
        else:
            # Overloaded Case 1 & 2: Estimasi generik kampus
            biaya_rata = jarak_km * 2500.0 + (berat_kg * 250.0)
            emisi_rata = jarak_km * 0.05
            return {
                "tipe_overload": "Estimasi Standar Kampus Hijau",
                "armada": "Rata-rata Armada Hijau UNESA",
                "biaya": round(biaya_rata, 2),
                "emisi_co2_kg": round(emisi_rata, 3),
                "waktu_menit": round((jarak_km / 25.0) * 60.0, 1),
                "karbon_dihemat_kg": round(max(0.0, (jarak_km * self.EMISI_STANDAR_KONVENSIONAL_PER_KM) - emisi_rata), 3)
            }

    # --------------------------------------------------------------------------
    # Manajemen Armada (CRUD)
    # --------------------------------------------------------------------------

    def tambah_armada(self, armada: Armada) -> None:
        """Menambahkan armada baru ke koleksi."""
        if any(a.id_armada == armada.id_armada for a in self.daftar_armada):
            raise ValueError(f"Armada dengan ID '{armada.id_armada}' sudah terdaftar.")
        self.daftar_armada.append(armada)
        self.simpan_data_ke_file()

    def hapus_armada(self, id_armada: str) -> bool:
        """Menghapus armada berdasarkan ID."""
        for i, a in enumerate(self.daftar_armada):
            if a.id_armada == id_armada:
                del self.daftar_armada[i]
                self.simpan_data_ke_file()
                return True
        return False

    def cari_armada_by_id(self, id_armada: str) -> Optional[Armada]:
        for a in self.daftar_armada:
            if a.id_armada.lower() == id_armada.lower():
                return a
        return None

    def get_armada_tersedia(self, kapasitas_butuh_kg: float = 0.0) -> List[Armada]:
        """Filter armada yang berstatus 'Tersedia' dan mencukupi kapasitas muatan."""
        hasil = []
        for a in self.daftar_armada:
            if a.status_operasional == "Tersedia":
                if kapasitas_butuh_kg <= 0 or a.kapasitas_maksimal_kg >= kapasitas_butuh_kg:
                    hasil.append(a)
        return hasil

    # --------------------------------------------------------------------------
    # Manajemen Permintaan Layanan & Dispatch
    # --------------------------------------------------------------------------

    def tambah_layanan(self, layanan: PermintaanLayanan) -> None:
        self.daftar_layanan.append(layanan)
        self.simpan_data_ke_file()

    def cari_layanan_by_id(self, id_layanan: str) -> Optional[PermintaanLayanan]:
        for l in self.daftar_layanan:
            if l.id_layanan.lower() == id_layanan.lower():
                return l
        return None

    def jalankan_dispatch(self, id_layanan: str, id_armada: str, 
                          id_operator: str) -> Dict[str, Any]:
        """
        Mengeksekusi dispatch pengiriman:
        1. Menghitung rute optimal menggunakan Algoritma Dijkstra pada CampusGraph.
        2. Menerapkan polimorfisme (Method Overriding) untuk biaya dan jejak karbon.
        3. Memperbarui status armada, layanan, dan operator.
        4. Menyimpan perubahan secara persisten.
        """
        layanan = self.cari_layanan_by_id(id_layanan)
        if not layanan:
            raise ValueError(f"Permintaan layanan {id_layanan} tidak ditemukan.")

        armada = self.cari_armada_by_id(id_armada)
        if not armada:
            raise ValueError(f"Armada {id_armada} tidak ditemukan.")

        operator = next((op for op in self.daftar_operator if op.id_operator == id_operator), None)
        if not operator:
            raise ValueError(f"Operator {id_operator} tidak ditemukan.")

        # Cek kapasitas
        if layanan.berat_muatan_kg > armada.kapasitas_maksimal_kg:
            raise ValueError(f"Berat muatan ({layanan.berat_muatan_kg} kg) melebihi kapasitas {armada.nama_kendaraan} ({armada.kapasitas_maksimal_kg} kg)!")

        # 1. Hitung rute terpendek dengan Dijkstra
        path, jarak_km = self.graph.dijkstra_rute_terpendek(layanan.asal, layanan.tujuan, armada.get_tipe_armada())
        if not path or jarak_km <= 0:
            jarak_km = 1.0  # Fallback minimum jika rute satu kompleks

        # 2. Hitung biaya dan emisi secara Polimorfik
        biaya_operasional = armada.hitung_biaya_operasional(jarak_km, layanan.berat_muatan_kg)
        biaya_akhir_layanan = layanan.hitung_total_tarif(jarak_km, armada.biaya_dasar_km)
        emisi_trip = armada.hitung_emisi_karbon(jarak_km, layanan.berat_muatan_kg)

        # Emisi yang dihemat dibandingkan mobil konvensional
        emisi_standar = jarak_km * self.EMISI_STANDAR_KONVENSIONAL_PER_KM
        karbon_dihemat = max(0.0, emisi_standar - emisi_trip)

        # Jika EV, kurangi baterai
        if isinstance(armada, KendaraanListrik):
            armada.kurangi_baterai_karena_perjalanan(jarak_km)

        # 3. Catat di riwayat armada & perbarui status
        armada.catat_perjalanan(layanan.asal, layanan.tujuan, jarak_km, layanan.berat_muatan_kg, biaya_operasional, emisi_trip)
        armada.set_status_operasional("Tersedia")

        layanan.set_status("Selesai")
        layanan.set_armada_assigned(armada.id_armada)
        layanan.set_biaya_akhir(biaya_akhir_layanan)

        operator.catat_trip_berhasil(karbon_dihemat, 5.0)

        self.simpan_data_ke_file()

        return {
            "status": "Sukses",
            "layanan_id": layanan.id_layanan,
            "armada_id": armada.id_armada,
            "operator": operator.nama,
            "rute": path,
            "jarak_km": jarak_km,
            "biaya_operasional": biaya_operasional,
            "biaya_layanan": biaya_akhir_layanan,
            "emisi_karbon_kg": emisi_trip,
            "karbon_dihemat_kg": round(karbon_dihemat, 3),
            "instruksi": layanan.get_instruksi_penanganan()
        }

    # --------------------------------------------------------------------------
    # Agregasi Statistik & KPI Hijau Kampus (Analytics)
    # --------------------------------------------------------------------------

    def hitung_statistik_kpi(self) -> Dict[str, Any]:
        """Menghitung ringkasan statistik dampak lingkungan dan operasional."""
        total_armada = len(self.daftar_armada)
        armada_tersedia = sum(1 for a in self.daftar_armada if a.status_operasional == "Tersedia")
        total_trip_selesai = sum(1 for l in self.daftar_layanan if l.status == "Selesai")
        total_pending = sum(1 for l in self.daftar_layanan if l.status == "Menunggu Dispatch")

        total_jarak_semua = sum(a.total_jarak_km for a in self.daftar_armada)
        total_karbon_dihemat = sum(op.karbon_dihemat_kg for op in self.daftar_operator)
        total_volume_kg = sum(l.berat_muatan_kg for l in self.daftar_layanan if l.status == "Selesai")

        # Hitung pohon setara yang diselamatkan (1 pohon menyerap ~21 kg CO2/tahun)
        pohon_setara = round(total_karbon_dihemat / 21.0, 1)

        return {
            "total_armada": total_armada,
            "armada_tersedia": armada_tersedia,
            "total_trip_selesai": total_trip_selesai,
            "total_pending": total_pending,
            "total_jarak_km": round(total_jarak_semua, 2),
            "total_karbon_dihemat_kg": round(total_karbon_dihemat, 2),
            "total_volume_kg": round(total_volume_kg, 2),
            "pohon_setara": pohon_setara
        }

    # --------------------------------------------------------------------------
    # Persistensi Data (JSON File)
    # --------------------------------------------------------------------------

    def simpan_data_ke_file(self) -> None:
        """Menyimpan seluruh kondisi aplikasi ke file JSON secara terstruktur."""
        data = {
            "armada": [a.to_dict() for a in self.daftar_armada],
            "layanan": [l.to_dict() for l in self.daftar_layanan],
            "operator": [op.to_dict() for op in self.daftar_operator]
        }
        with open(self.save_file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def muat_data_dari_file(self) -> None:
        """Memuat data JSON dan merekonstruksi objek model berbasis OOP."""
        try:
            with open(self.save_file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            self.daftar_armada.clear()
            for item in data.get("armada", []):
                tipe = item.get("tipe", "")
                if "Listrik" in tipe or "EV" in tipe:
                    obj = KendaraanListrik(
                        item["id_armada"], item["nama_kendaraan"], item["kapasitas_maksimal_kg"],
                        item["biaya_dasar_km"], item["lokasi_saat_ini"],
                        item.get("kapasitas_baterai_kwh", 45.0), item.get("persentase_baterai", 100.0)
                    )
                elif "Sepeda" in tipe:
                    obj = SepedaKargo(
                        item["id_armada"], item["nama_kendaraan"], item["kapasitas_maksimal_kg"],
                        item["biaya_dasar_km"], item["lokasi_saat_ini"],
                        item.get("bantuan_listrik", True), item.get("insentif_gowes_per_km", 2000.0)
                    )
                else:
                    obj = TrukDaurUlang(
                        item["id_armada"], item["nama_kendaraan"], item["kapasitas_maksimal_kg"],
                        item["biaya_dasar_km"], item["lokasi_saat_ini"],
                        item.get("konsumsi_liter_per_km", 0.20), item.get("ada_kompaktor", True)
                    )
                obj.set_status_operasional(item.get("status_operasional", "Tersedia"))
                obj.tambah_jarak_tempuh(item.get("total_jarak_km", 0.0))
                self.daftar_armada.append(obj)

            self.daftar_operator.clear()
            for item in data.get("operator", []):
                op = OperatorLogistik(item["id_operator"], item["nama"], item["nim_nip"], item["kontak"], item.get("armada_keahlian", "Semua"))
                op.set_status(item.get("status", "Tersedia"))
                op.catat_trip_berhasil(item.get("karbon_dihemat_kg", 0.0), item.get("rating_hijau", 5.0))
                self.daftar_operator.append(op)

            self.daftar_layanan.clear()
            for item in data.get("layanan", []):
                tipe = item.get("tipe_layanan", "")
                if "Express" in tipe:
                    lay = PermintaanExpress(
                        item["id_layanan"], item["nama_pengirim"], item["asal"], item["tujuan"],
                        item["berat_muatan_kg"], item["deskripsi_barang"], item["kategori_sampah"]
                    )
                elif "B3" in tipe:
                    lay = PermintaanKhususB3(
                        item["id_layanan"], item["nama_pengirim"], item["asal"], item["tujuan"],
                        item["berat_muatan_kg"], item["deskripsi_barang"], item["kategori_sampah"]
                    )
                else:
                    lay = PermintaanReguler(
                        item["id_layanan"], item["nama_pengirim"], item["asal"], item["tujuan"],
                        item["berat_muatan_kg"], item["deskripsi_barang"], item["kategori_sampah"]
                    )
                lay.set_status(item.get("status", "Menunggu Dispatch"))
                lay.set_armada_assigned(item.get("armada_assigned", "-"))
                lay.set_biaya_akhir(item.get("biaya_akhir", 0.0))
                self.daftar_layanan.append(lay)

        except Exception as e:
            # Fallback jika file rusak
            self.inisialisasi_data_awal()

