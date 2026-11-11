# ==============================================================================
# File: services/report_service.py
# Deskripsi: Layanan Ekspor Data & Pelaporan (CSV & JSON) untuk Integrasi Data
# dan Audit Jejak Karbon Kampus Berkelanjutan UNESA.
# ==============================================================================

import csv
import json
import os
from datetime import datetime
from typing import Dict, Any, List

from services.logistics_manager import LogisticsManager


class ReportService:
    """
    Layanan untuk mengekspor data operasional dan statistik ke format CSV dan JSON.
    Memenuhi kriteria rubrik UAS: Integrasi Fitur Tambahan (Ekspor Data).
    """

    def __init__(self, manager: LogisticsManager):
        self.manager = manager
        self.export_dir = os.path.join(self.manager.data_dir, "exports")
        os.makedirs(self.export_dir, exist_ok=True)

    def ekspor_layanan_ke_csv(self, filename: str = None) -> str:
        """Mengekspor seluruh riwayat permintaan layanan ke file CSV."""
        if not filename:
            waktu_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"laporan_layanan_{waktu_str}.csv"

        filepath = os.path.join(self.export_dir, filename)

        fieldnames = [
            "ID Layanan", "Tipe Layanan", "Pengirim", "Asal", "Tujuan",
            "Berat (kg)", "Kategori Sampah/Barang", "Status",
            "Armada Ditugaskan", "Biaya Akhir (Rp)", "Waktu Permintaan"
        ]

        with open(filepath, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for lay in self.manager.daftar_layanan:
                writer.writerow({
                    "ID Layanan": lay.id_layanan,
                    "Tipe Layanan": lay.get_tipe_layanan(),
                    "Pengirim": lay.nama_pengirim,
                    "Asal": lay.asal,
                    "Tujuan": lay.tujuan,
                    "Berat (kg)": lay.berat_muatan_kg,
                    "Kategori Sampah/Barang": lay.kategori_sampah,
                    "Status": lay.status,
                    "Armada Ditugaskan": lay.armada_assigned,
                    "Biaya Akhir (Rp)": lay.biaya_akhir,
                    "Waktu Permintaan": lay.to_dict().get("waktu_permintaan", "")
                })

        return filepath

    def ekspor_armada_ke_csv(self, filename: str = None) -> str:
        """Mengekspor status seluruh armada logistik ke file CSV."""
        if not filename:
            waktu_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"laporan_armada_{waktu_str}.csv"

        filepath = os.path.join(self.export_dir, filename)

        fieldnames = [
            "ID Armada", "Nama Kendaraan", "Jenis Armada", "Lokasi Terkini",
            "Status Operasional", "Kapasitas Maksimal (kg)", "Biaya per Km (Rp)",
            "Total Jarak Tempuh (km)", "Spesifikasi Khusus"
        ]

        with open(filepath, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for arm in self.manager.daftar_armada:
                writer.writerow({
                    "ID Armada": arm.id_armada,
                    "Nama Kendaraan": arm.nama_kendaraan,
                    "Jenis Armada": arm.get_tipe_armada(),
                    "Lokasi Terkini": arm.lokasi_saat_ini,
                    "Status Operasional": arm.status_operasional,
                    "Kapasitas Maksimal (kg)": arm.kapasitas_maksimal_kg,
                    "Biaya per Km (Rp)": arm.biaya_dasar_km,
                    "Total Jarak Tempuh (km)": arm.total_jarak_km,
                    "Spesifikasi Khusus": arm.get_spesifikasi_ringkas()
                })

        return filepath

    def ekspor_audit_lengkap_ke_json(self, filename: str = None) -> str:
        """Mengekspor laporan audit menyeluruh (KPI + Armada + Layanan + Operator) ke format JSON."""
        if not filename:
            waktu_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"audit_lengkap_ecocampus_{waktu_str}.json"

        filepath = os.path.join(self.export_dir, filename)

        data_audit = {
            "judul": "Audit Lingkungan & Logistik Berkelanjutan EcoLogix UNESA",
            "waktu_generate": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "kpi_keberlanjutan": self.manager.hitung_statistik_kpi(),
            "armada": [a.to_dict() for a in self.manager.daftar_armada],
            "layanan": [l.to_dict() for l in self.manager.daftar_layanan],
            "operator": [op.to_dict() for op in self.manager.daftar_operator],
            "taksonomi_pohon": self.manager.tree_kategori.root.to_dict()
        }

        with open(filepath, mode="w", encoding="utf-8") as f:
            json.dump(data_audit, f, indent=2, ensure_ascii=False)

        return filepath

