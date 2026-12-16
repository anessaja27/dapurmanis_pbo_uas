# ==============================================================================
# File: models/pesanan.py
# Deskripsi: Hierarki Kelas Transaksi Pesanan Bakery Dapur Manis.
# Mendukung Multi Add-on, Tulisan Kue, Koordinat & Jarak Pengiriman (Haversine/
# Dijkstra), serta Formula Ongkir `fn_hitung_ongkir` dari db_dapurmanis.
# ==============================================================================

import math
from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Dict, Any, Optional


class Pesanan(ABC):
    """
    Kelas Induk Abstrak untuk Transaksi Pesanan Dapur Manis.
    
    Penerapan Konsep OOP:
    - Encapsulation: Mengenkapsulasi subtotal, diskon voucher, total bayar,
      dan daftar rincian item pesanan (termasuk varian porsi, multi add-on, tulisan kue).
    - Inheritance: Diturunkan ke PesananDineInTakeaway, PesananDelivery, dan PesananCustomCatering.
    - Polymorphism: hitung_total_akhir() dan get_biaya_layanan_tambahan()
      memiliki perilaku unik di tiap kelas turunan.
    """

    def __init__(self, id_pesanan: str, nama_pelanggan: str, kontak_wa: str,
                 metode_bayar: str = "QRIS"):
        self._id_pesanan: str = id_pesanan
        self._nama_pelanggan: str = nama_pelanggan
        self._kontak_wa: str = kontak_wa
        self._metode_bayar: str = metode_bayar
        self._status_proses: str = "Menunggu Konfirmasi"
        self._waktu_dibuat: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self._tanggal_kirim: str = datetime.now().strftime("%Y-%m-%d")
        self._waktu_kirim: str = "10:00 - 12:00"
        self._catatan_pesanan: str = "Tidak ada catatan"

        # Private
        self.__items: List[Dict[str, Any]] = []
        self.__subtotal: float = 0.0
        self.__diskon_voucher: float = 0.0
        self.__kode_voucher_terpakai: str = "-"
        self.__ongkos_kirim: float = 0.0

    @property
    def id_pesanan(self) -> str:
        return self._id_pesanan

    @property
    def nama_pelanggan(self) -> str:
        return self._nama_pelanggan

    @property
    def metode_bayar(self) -> str:
        return self._metode_bayar

    @property
    def status_proses(self) -> str:
        return self._status_proses

    def set_status_proses(self, status_baru: str) -> None:
        self._status_proses = status_baru

    @property
    def subtotal(self) -> float:
        return self.__subtotal

    @property
    def diskon_voucher(self) -> float:
        return self.__diskon_voucher

    @property
    def ongkos_kirim(self) -> float:
        return self.__ongkos_kirim

    def set_ongkos_kirim(self, nilai: float) -> None:
        self.__ongkos_kirim = max(0.0, float(nilai))

    def set_voucher(self, kode: str, diskon: float) -> None:
        self.__kode_voucher_terpakai = kode
        self.__diskon_voucher = float(diskon)

    def tambah_item(self, id_produk: str, nama: str, kategori: str, harga: float, qty: int,
                    kode_porsi: str = "slice", nama_porsi: str = "Reguler",
                    addons: Optional[List[Dict[str, Any]]] = None,
                    tulisan_kue: str = "") -> None:
        """Menambahkan produk (beserta varian porsi, multi add-on, dan tulisan kue) ke pesanan."""
        if qty <= 0:
            raise ValueError("Kuantitas produk yang dipesan harus lebih dari 0.")
        addon_list = addons if addons else []
        total_addon_per_unit = sum(float(ad.get("harga_addon", 0.0)) for ad in addon_list)
        sub = (harga + total_addon_per_unit) * qty
        self.__items.append({
            "id_produk": id_produk,
            "nama": nama,
            "kategori": kategori,
            "kode_porsi": kode_porsi,
            "nama_porsi": nama_porsi,
            "harga": harga,
            "qty": qty,
            "addons": addon_list,
            "tulisan_kue": tulisan_kue,
            "subtotal": sub
        })
        self.__subtotal += sub

    def get_items(self) -> List[Dict[str, Any]]:
        return list(self.__items)

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Abstract Methods
    # --------------------------------------------------------------------------

    @abstractmethod
    def get_biaya_layanan_tambahan(self) -> float:
        """Menghitung biaya kemasan, box khusus, atau setup pesta."""
        pass

    @abstractmethod
    def get_tipe_pesanan(self) -> str:
        """Jenis pesanan (Takeaway, Delivery Kurir, Custom Event)."""
        pass

    def hitung_total_akhir(self) -> float:
        """Kalkulasi total akhir dengan polimorfisme biaya layanan tambahan."""
        biaya_layanan = self.get_biaya_layanan_tambahan()
        total = self.__subtotal - self.__diskon_voucher + self.__ongkos_kirim + biaya_layanan
        return max(0.0, round(total, 2))

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id_pesanan": self._id_pesanan,
            "tipe_pesanan": self.get_tipe_pesanan(),
            "nama_pelanggan": self._nama_pelanggan,
            "kontak_wa": self._kontak_wa,
            "metode_bayar": self._metode_bayar,
            "status_proses": self._status_proses,
            "waktu_dibuat": self._waktu_dibuat,
            "tanggal_kirim": self._tanggal_kirim,
            "waktu_kirim": self._waktu_kirim,
            "catatan_pesanan": self._catatan_pesanan,
            "subtotal": self.__subtotal,
            "diskon_voucher": self.__diskon_voucher,
            "kode_voucher": self.__kode_voucher_terpakai,
            "ongkir": self.__ongkos_kirim,
            "biaya_layanan": self.get_biaya_layanan_tambahan(),
            "total_akhir": self.hitung_total_akhir(),
            "items": self.__items
        }


# ==============================================================================
# SUBCLASSES DARI PESANAN (Inheritance & Polymorphism)
# ==============================================================================

class PesananDineInTakeaway(Pesanan):
    """Pesanan Ambil di Toko / Takeaway (pickup) tanpa ongkos kirim."""

    def get_biaya_layanan_tambahan(self) -> float:
        return 0.0  # Pickup langsung di toko gratis kemasan standar

    def get_tipe_pesanan(self) -> str:
        return "Ambil di Toko (Pickup)"


class PesananDelivery(Pesanan):
    """
    Pesanan pesan antar dengan armada kurir toko Dapur Manis.
    Menggunakan formula `fn_hitung_ongkir` dari db_dapurmanis:
    - <= 2.0 km -> Ongkir dasar Rp 5.000
    - >  2.0 km -> Rp 5.000 + ceil(jarak - 2.0) * Rp 2.500
    """

    ONGKIR_DASAR: float = 5000.0
    JARAK_DASAR_KM: float = 2.0
    TARIF_PER_KM: float = 2500.0

    def __init__(self, id_pesanan: str, nama_pelanggan: str, kontak_wa: str,
                 alamat_tujuan: str, jarak_km: float, metode_bayar: str = "QRIS",
                 latitude_tujuan: Optional[float] = None,
                 longitude_tujuan: Optional[float] = None):
        super().__init__(id_pesanan, nama_pelanggan, kontak_wa, metode_bayar)
        self.alamat_tujuan: str = alamat_tujuan
        self.jarak_km: float = float(jarak_km)
        self.latitude_tujuan: Optional[float] = latitude_tujuan
        self.longitude_tujuan: Optional[float] = longitude_tujuan
        self.set_ongkos_kirim(self.hitung_ongkir_fn(self.jarak_km))

    @classmethod
    def hitung_ongkir_fn(cls, jarak_km: float) -> float:
        """Implementasi Python setara Stored Function `fn_hitung_ongkir(jarak)`."""
        if jarak_km <= 0:
            return 0.0
        if jarak_km <= cls.JARAK_DASAR_KM:
            return cls.ONGKIR_DASAR
        tambahan_km = math.ceil(jarak_km - cls.JARAK_DASAR_KM)
        return cls.ONGKIR_DASAR + (tambahan_km * cls.TARIF_PER_KM)

    def get_biaya_layanan_tambahan(self) -> float:
        return 0.0  # Ongkir sudah mencakup thermal safe delivery box

    def get_tipe_pesanan(self) -> str:
        return "Pesan Antar (Delivery)"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "alamat_tujuan": self.alamat_tujuan,
            "jarak_km": self.jarak_km,
            "latitude_tujuan": self.latitude_tujuan,
            "longitude_tujuan": self.longitude_tujuan
        })
        return data


class PesananCustomCatering(Pesanan):
    """Pesanan paket katering / ulang tahun dengan dekorasi dan topper spesial."""

    def __init__(self, id_pesanan: str, nama_pelanggan: str, kontak_wa: str,
                 pesan_ucapan: str = "", include_lilin_pesta: bool = True,
                 metode_bayar: str = "Transfer Bank BCA"):
        super().__init__(id_pesanan, nama_pelanggan, kontak_wa, metode_bayar)
        self.pesan_ucapan: str = pesan_ucapan
        self.include_lilin_pesta: bool = include_lilin_pesta

    def get_biaya_layanan_tambahan(self) -> float:
        return 15000.0  # Biaya dekorasi cake board custom & box hampers eksklusif

    def get_tipe_pesanan(self) -> str:
        return "Custom Event / Katering"
