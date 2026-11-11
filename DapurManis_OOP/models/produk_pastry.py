# ==============================================================================
# File: models/produk_pastry.py
# Deskripsi: Subclass Produk Bakery untuk Pastry, Croissant, dan Danish.
# Mengimplementasikan Inheritance dan Polymorphism (Method Overriding).
# ==============================================================================

from typing import Dict, Any
from .base_produk import ProdukBakery


class PastryCroissant(ProdukBakery):
    """
    Kelas turunan yang merepresentasikan Viennoiserie & French Pastry renyah.
    
    Penerapan Konsep OOP:
    1. Inheritance: Menurunkan logika dari `ProdukBakery`.
    2. Encapsulation: Mengisolasi teknik laminasi butter Prancis (__layer_butter)
       dan rekomendasi pemanasan oven (__menit_hangat).
    3. Polymorphism: Menentukan formula harga berbasis mentega impor (French Butter)
       dan karakteristik daya simpan suhu ruang.
    """

    BIAYA_FRENCH_BUTTER_PREMIUM: float = 6500.0  # Biaya mentega impor laktosa tinggi

    def __init__(self, id_produk: str, nama_produk: str, hpp: float,
                 margin_persen: float = 38.0, stok_awal: int = 25,
                 layer_butter: int = 27, menit_hangat: int = 3,
                 deskripsi: str = "", gambar_file: str = "croissant.jpg"):
        super().__init__(id_produk, nama_produk, "Pastry & Croissant", hpp, margin_persen, stok_awal, deskripsi, gambar_file)

        self.__layer_butter: int = int(layer_butter)
        self.__menit_hangat: int = int(menit_hangat)

    @property
    def layer_butter(self) -> int:
        return self.__layer_butter

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Method Overriding
    # --------------------------------------------------------------------------

    def hitung_harga_jual(self) -> float:
        """
        Overriding: Menghitung harga jual berbasis biaya laminasi butter lipat Prancis.
        """
        margin_nominal = self.hpp * (self.margin_persen / 100.0)
        harga_dasar = self.hpp + margin_nominal + self.BIAYA_FRENCH_BUTTER_PREMIUM
        return round(harga_dasar / 1000.0) * 1000.0

    def hitung_lama_simpan_hari(self) -> int:
        """Overriding: Pastry renyah bertahan 2 hari untuk menjaga tekstur renyah optimal."""
        return 2

    def get_instruksi_penyimpanan(self) -> str:
        return f"Simpan di suhu ruang dalam wadah kedap udara. Hangatkan di oven/airfryer 180°C selama {self.__menit_hangat} menit agar kembali renyah."

    def get_tipe_spesifikasi(self) -> str:
        return f"French Butter Lamination ({self.__layer_butter} Layers) | Flaky & Golden Crust"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "layer_butter": self.__layer_butter,
            "menit_hangat": self.__menit_hangat
        })
        return data

