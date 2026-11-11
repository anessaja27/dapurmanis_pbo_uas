# ==============================================================================
# File: models/pesanan.py
# Deskripsi: Hierarki Kelas Transaksi Pesanan Bakery Dapur Manis.
# Menerapkan Abstraction, Encapsulation, Inheritance, dan Polymorphism.
# ==============================================================================

from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Dict, Any


class Pesanan(ABC):
    """
    Kelas Induk Abstrak untuk Transaksi Pesanan Dapur Manis.
    
    Penerapan Konsep OOP:
    - Encapsulation: Mengenkapsulasi subtotal, diskon voucher, total bayar,
      dan daftar rincian item pesanan.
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
        self._status_proses: str = "Menunggu Konfirmasi"  # Menunggu Konfirmasi, Sedang Dipanggang, Siap Diambil/Kirim, Selesai
        self._waktu_dibuat: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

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

    def tambah_item(self, id_produk: str, nama: str, kategori: str, harga: float, qty: int) -> None:
        """Menambahkan produk ke daftar keranjang pesanan."""
        if qty <= 0:
            raise ValueError("Kuantitas produk yang dipesan harus lebih dari 0.")
        sub = harga * qty
        self.__items.append({
            "id_produk": id_produk,
            "nama": nama,
            "kategori": kategori,
            "harga": harga,
            "qty": qty,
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
    """Pesanan Ambil di Toko / Takeaway dengan kemasan paper bag ramah lingkungan."""

    def get_biaya_layanan_tambahan(self) -> float:
        return 2000.0  # Biaya eco-friendly bag

    def get_tipe_pesanan(self) -> str:
        return "Ambil di Toko (Takeaway)"


class PesananDelivery(Pesanan):
    """Pesanan pesan antar dengan armada kurir toko Dapur Manis."""

    def __init__(self, id_pesanan: str, nama_pelanggan: str, kontak_wa: str,
                 alamat_tujuan: str, jarak_km: float, metode_bayar: str = "QRIS"):
        super().__init__(id_pesanan, nama_pelanggan, kontak_wa, metode_bayar)
        self.alamat_tujuan: str = alamat_tujuan
        self.jarak_km: float = float(jarak_km)
        # Set ongkir otomatis berbasis jarak (Rp 2.500/km)
        self.set_ongkos_kirim(self.jarak_km * 2500.0)

    def get_biaya_layanan_tambahan(self) -> float:
        return 3000.0  # Biaya thermal safe wrap agar kue tidak rusak di jalan

    def get_tipe_pesanan(self) -> str:
        return "Pesan Antar (Delivery)"


class PesananCustomCatering(Pesanan):
    """Pesanan paket katering / ulang tahun dengan dekorasi dan topper spesial."""

    def __init__(self, id_pesanan: str, nama_pelanggan: str, kontak_wa: str,
                 pesan_ucapan: str = "", include_lilin_pesta: bool = True):
        super().__init__(id_pesanan, nama_pelanggan, kontak_wa, "Transfer Bank")
        self.pesan_ucapan: str = pesan_ucapan
        self.include_lilin_pesta: bool = include_lilin_pesta

    def get_biaya_layanan_tambahan(self) -> float:
        return 20000.0  # Biaya dekorasi cake board custom & lilin ulir emas

    def get_tipe_pesanan(self) -> str:
        return "Custom Event / Katering"

