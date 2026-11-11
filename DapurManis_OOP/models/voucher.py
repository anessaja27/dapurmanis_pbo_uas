# ==============================================================================
# File: models/voucher.py
# Deskripsi: Model Smart Voucher Diskon Dapur Manis dengan Evaluasi Kelayakan.
# Mengimplementasikan prinsip Encapsulation dan Logika Diskon Terpadu.
# ==============================================================================

from typing import Dict, Any, List, Tuple


class VoucherPromo:
    """
    Kelas yang merepresentasikan Voucher Promo Dapur Manis.
    
    Penerapan Konsep OOP:
    - Encapsulation: Mengenkapsulasi kode promo, tipe potongan (persentase vs flat),
      nilai diskon, dan batas minimal belanja.
    """

    def __init__(self, kode: str, nama_promo: str, tipe: str,
                 nilai: float, min_belanja: float = 0.0, kategori_khusus: str = "Semua"):
        self._kode: str = kode.upper()
        self._nama_promo: str = nama_promo
        self._kategori_khusus: str = kategori_khusus  # "Semua", "Pastry & Croissant", "Cake & Tart", "Donat Gourmet"

        # Private
        self.__tipe: str = tipe  # "persen", "potongan_tetap", "gratis_ongkir"
        self.__nilai: float = float(nilai)
        self.__min_belanja: float = float(min_belanja)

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

    def cek_kelayakan(self, subtotal: float, kategori_terbeli: List[str]) -> Tuple[bool, str]:
        """Memeriksa apakah keranjang belanja memenuhi syarat penggunaan voucher."""
        if subtotal < self.__min_belanja:
            kekurangan = self.__min_belanja - subtotal
            return False, f"Minimal belanja Rp {self.__min_belanja:,.0f} (Kurang Rp {kekurangan:,.0f})"

        if self._kategori_khusus != "Semua" and self._kategori_khusus not in kategori_terbeli:
            return False, f"Hanya berlaku untuk pembelian produk kategori '{self._kategori_khusus}'"

        return True, "Voucher memenuhi syarat dan siap digunakan!"

    def hitung_potongan(self, subtotal: float, ongkir: float = 0.0) -> float:
        """Menghitung besaran rupiah potongan harga."""
        if self.__tipe == "persen":
            potongan = subtotal * (self.__nilai / 100.0)
            return round(min(potongan, subtotal), 2)
        elif self.__tipe == "potongan_tetap":
            return round(min(self.__nilai, subtotal), 2)
        elif self.__tipe == "gratis_ongkir":
            return round(ongkir, 2)
        return 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "kode": self._kode,
            "nama_promo": self._nama_promo,
            "tipe": self.__tipe,
            "nilai": self.__nilai,
            "min_belanja": self.__min_belanja,
            "kategori_khusus": self._kategori_khusus
        }

