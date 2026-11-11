# ==============================================================================
# File: services/report_service.py
# Deskripsi: Layanan Ekspor Laporan Finansial dan Transaksi Toko Dapur Manis (CSV & JSON).
# ==============================================================================

import csv
import json
import os
from datetime import datetime
from services.bakery_manager import BakeryManager


class ReportService:
    def __init__(self, manager: BakeryManager):
        self.manager = manager
        self.export_dir = os.path.join(self.manager.data_dir, "exports")
        os.makedirs(self.export_dir, exist_ok=True)

    def ekspor_penjualan_ke_csv(self, filename: str = None) -> str:
        if not filename:
            waktu_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"laporan_penjualan_dapurmanis_{waktu_str}.csv"

        filepath = os.path.join(self.export_dir, filename)

        fieldnames = [
            "ID Pesanan", "Tipe Pesanan", "Pelanggan", "Kontak WA",
            "Metode Bayar", "Status", "Subtotal (Rp)", "Diskon (Rp)",
            "Ongkir (Rp)", "Biaya Layanan (Rp)", "Total Akhir (Rp)", "Waktu"
        ]

        with open(filepath, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for p in self.manager.riwayat_pesanan:
                writer.writerow({
                    "ID Pesanan": p.id_pesanan,
                    "Tipe Pesanan": p.get_tipe_pesanan(),
                    "Pelanggan": p.nama_pelanggan,
                    "Kontak WA": p.to_dict().get("kontak_wa", ""),
                    "Metode Bayar": p.to_dict().get("metode_bayar", ""),
                    "Status": p.status_proses,
                    "Subtotal (Rp)": p.subtotal,
                    "Diskon (Rp)": p.diskon_voucher,
                    "Ongkir (Rp)": p.ongkos_kirim,
                    "Biaya Layanan (Rp)": p.get_biaya_layanan_tambahan(),
                    "Total Akhir (Rp)": p.hitung_total_akhir(),
                    "Waktu": p.to_dict().get("waktu_dibuat", "")
                })

        return filepath

    def ekspor_audit_bakery_ke_json(self, filename: str = None) -> str:
        if not filename:
            waktu_str = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"audit_lengkap_dapurmanis_{waktu_str}.json"

        filepath = os.path.join(self.export_dir, filename)

        data = {
            "nama_usaha": "Dapur Manis Bakery & Patisserie Enterprise",
            "waktu_generate": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "ringkasan_bisnis": self.manager.hitung_ringkasan_bisnis(),
            "katalog": [p.to_dict() for p in self.manager.katalog],
            "pesanan": [p.to_dict() for p in self.manager.riwayat_pesanan],
            "vouchers": [v.to_dict() for v in self.manager.vouchers],
            "pohon_resep": self.manager.tree_resep.root.to_dict()
        }

        with open(filepath, mode="w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        return filepath

