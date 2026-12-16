# ==============================================================================
# File: models/voucher.py
# Deskripsi: Model Smart Voucher Diskon Dapur Manis dengan Evaluasi Kelayakan,
# Kuota, Status Aktif, dan Tenggat Waktu sesuai `voucher_promo` di db_dapurmanis.
# ==============================================================================

from datetime import date
from typing import Dict, Any, List, Tuple


class VoucherPromo:
    """
    Kelas yang merepresentasikan Voucher Promo Dapur Manis.
    
    Penerapan Konsep OOP:
    - Encapsulation: Mengenkapsulasi kode promo, tipe potongan (persen, potongan,
      ongkir), nilai diskon, batas minimal belanja, kuota, dan tenggat waktu.
    """

    def __init__(self, kode: str, nama_promo: str, tipe: str,
                 nilai: float, min_belanja: float = 0.0, kategori_khusus: str = "Semua",
                 kuota: int = 50, status_voucher: str = "Aktif",
                 tgl_mulai: str = "2026-01-01", tgl_berakhir: str = "2027-12-31"):
        self._kode: str = kode.upper()
        self._nama_promo: str = nama_promo
        self._kategori_khusus: str = kategori_khusus

        # Private
        self.__tipe: str = tipe  # "persen", "potongan", "potongan_tetap", "ongkir", "gratis_ongkir"
        self.__nilai: float = float(nilai)
        self.__min_belanja: float = float(min_belanja)
        self.__kuota: int = int(kuota)
        self.__status_voucher: str = status_voucher
        self.__tgl_mulai: str = tgl_mulai
        self.__tgl_berakhir: str = tgl_berakhir

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama_promo(self) -> str:
        return self._nama_promo

    @property
    def tipe(self) -> str:
        return self.__tipe

    @property
    def nilai(self) -> float:
        return self.__nilai

    @property
    def min_belanja(self) -> float:
        return self.__min_belanja

    @property
    def kuota(self) -> int:
        return self.__kuota

    @property
    def status_voucher(self) -> str:
        return self.__status_voucher

    @property
    def tgl_mulai(self) -> str:
        return self.__tgl_mulai

    @property
    def tgl_berakhir(self) -> str:
        return self.__tgl_berakhir

    def pakai_kuota(self) -> None:
        if self.__kuota > 0:
            self.__kuota -= 1

    def cek_kelayakan(self, subtotal: float, kategori_terbeli: List[str]) -> Tuple[bool, str]:
        """Memeriksa apakah keranjang belanja memenuhi syarat status, kuota, tanggal, dan minimal belanja."""
        if self.__status_voucher != "Aktif":
            return False, f"Voucher {self._kode} sedang Nonaktif."

        if self.__kuota <= 0:
            return False, f"Kuota voucher {self._kode} sudah habis."

        hari_ini = date.today().isoformat()
        if not (self.__tgl_mulai <= hari_ini <= self.__tgl_berakhir):
            return False, f"Voucher {self._kode} hanya berlaku {self.__tgl_mulai} s/d {self.__tgl_berakhir}."

        if subtotal < self.__min_belanja:
            kekurangan = self.__min_belanja - subtotal
            return False, f"Minimal belanja Rp {self.__min_belanja:,.0f} (Kurang Rp {kekurangan:,.0f})"

        if self._kategori_khusus != "Semua" and self._kategori_khusus not in kategori_terbeli:
            return False, f"Hanya berlaku untuk pembelian produk kategori '{self._kategori_khusus}'"

        return True, "Voucher memenuhi syarat dan siap digunakan!"

    def hitung_potongan(self, subtotal: float, ongkir: float = 0.0) -> float:
        """Menghitung besaran rupiah potongan harga."""
        if self.__status_voucher != "Aktif" or self.__kuota <= 0:
            return 0.0
        if self.__tipe == "persen":
            potongan = subtotal * (self.__nilai / 100.0)
            return round(min(potongan, subtotal), 2)
        elif self.__tipe in ("potongan", "potongan_tetap"):
            return round(min(self.__nilai, subtotal), 2)
        elif self.__tipe in ("ongkir", "gratis_ongkir"):
            if ongkir <= 0:
                return 0.0
            maks = self.__nilai if self.__nilai > 0 else ongkir
            return round(min(ongkir, maks), 2)
        return 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "kode": self._kode,
            "nama_promo": self._nama_promo,
            "tipe": self.__tipe,
            "nilai": self.__nilai,
            "min_belanja": self.__min_belanja,
            "kategori_khusus": self._kategori_khusus,
            "kuota": self.__kuota,
            "status_voucher": self.__status_voucher,
            "tgl_mulai": self.__tgl_mulai,
            "tgl_berakhir": self.__tgl_berakhir
        }
