# ==============================================================================
# File: models/produk_cookies.py
# Deskripsi: Subclass Produk Bakery untuk kategori Cookies & Macaron Dapur Manis.
# Mengimplementasikan Inheritance dan Polymorphism (Method Overriding).
# ==============================================================================

from typing import Dict, Any
from .base_produk import ProdukBakery


class CookiesMacaron(ProdukBakery):
    """
    Kelas turunan yang merepresentasikan Soft Cookies & French Almond Macaron.
    
    Penerapan Konsep OOP:
    1. Inheritance: Mewarisi atribut dan metode dari `ProdukBakery`.
    2. Encapsulation: Mengenkapsulasi jenis tepung almond/cokelat (__bahan_utama)
       dan kemasan toples kedap udara (__kemasan_jar).
    3. Polymorphism: Meng-override metode perhitungan harga jual dan masa simpan
       kering yang jauh lebih panjang (14 hari).
    """

    BIAYA_KEMASAN_GIFT_BOX: float = 5500.0

    def __init__(self, id_produk: str, nama_produk: str, hpp: float,
                 margin_persen: float = 42.0, stok_awal: int = 30,
                 bahan_utama: str = "California Almond & Belgian Choco", kemasan_jar: bool = True,
                 deskripsi: str = "", gambar_file: str = "cookies.jpg"):
        super().__init__(id_produk, nama_produk, "Cookies & Macaron", hpp, margin_persen, stok_awal, deskripsi, gambar_file)

        self.__bahan_utama: str = bahan_utama
        self.__kemasan_jar: bool = kemasan_jar

    @property
    def bahan_utama(self) -> str:
        return self.__bahan_utama

    @property
    def kemasan_jar(self) -> bool:
        return self.__kemasan_jar

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Method Overriding
    # --------------------------------------------------------------------------

    def hitung_harga_jual(self) -> float:
        margin_nominal = self.hpp * (self.margin_persen / 100.0)
        biaya_kemasan = self.BIAYA_KEMASAN_GIFT_BOX if self.__kemasan_jar else 2000.0
        harga_dasar = self.hpp + margin_nominal + biaya_kemasan
        return round(harga_dasar / 1000.0) * 1000.0

    def hitung_lama_simpan_hari(self) -> int:
        """Overriding: Cookies & macaron kering bertahan hingga 14 hari dalam toples kedap udara."""
        return 14

    def get_instruksi_penyimpanan(self) -> str:
        return "Simpan dalam toples/wadah kedap udara di tempat sejuk dan kering. Tahan hingga 14 hari."

    def get_tipe_spesifikasi(self) -> str:
        kemasan = "Gift Box / Jar Kedap" if self.__kemasan_jar else "Soft Pack"
        return f"Bahan: {self.__bahan_utama} | {kemasan} | Tahan 14 Hari"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "bahan_utama": self.__bahan_utama,
            "kemasan_jar": self.__kemasan_jar
        })
        return data
