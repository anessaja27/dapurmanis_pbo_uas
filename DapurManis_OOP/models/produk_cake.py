# ==============================================================================
# File: models/produk_cake.py
# Deskripsi: Subclass Produk Bakery untuk Cake, Tart & Cheesecake Dapur Manis.
# Mengimplementasikan Inheritance dan Polymorphism (Method Overriding).
# ==============================================================================

from typing import Dict, Any
from .base_produk import ProdukBakery


class CakeTart(ProdukBakery):
    """
    Kelas turunan yang merepresentasikan Cake, Tart, dan Cheesecake Premium.
    
    Penerapan Konsep OOP:
    1. Inheritance: Mewarisi atribut dan metode dari `ProdukBakery`.
    2. Encapsulation: Mengenkapsulasi ukuran diameter cake (__diameter_cm)
       dan jenis frosting dekorasi (__tipe_frosting).
    3. Polymorphism: Meng-override metode perhitungan harga jual berbasis 
       komponen dekorasi artistik dan daya simpan chiller kulkas.
    """

    BIAYA_BOX_EXCLUSIVE: float = 12000.0  # Biaya box eksklusif cake per unit

    def __init__(self, id_produk: str, nama_produk: str, hpp: float,
                 margin_persen: float = 45.0, stok_awal: int = 15,
                 diameter_cm: int = 18, tipe_frosting: str = "Cream Cheese Premium",
                 deskripsi: str = "", gambar_file: str = "shortcake.jpg"):
        super().__init__(id_produk, nama_produk, "Cake & Tart", hpp, margin_persen, stok_awal, deskripsi, gambar_file)

        self.__diameter_cm: int = int(diameter_cm)
        self.__tipe_frosting: str = tipe_frosting

    @property
    def diameter_cm(self) -> int:
        return self.__diameter_cm

    @property
    def tipe_frosting(self) -> str:
        return self.__tipe_frosting

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Method Overriding
    # --------------------------------------------------------------------------

    def hitung_harga_jual(self) -> float:
        """
        Overriding: Harga jual cake dihitung dari HPP + margin keuntungan +
        komponen dekorasi frosting dan box eksklusif Dapur Manis.
        """
        margin_nominal = self.hpp * (self.margin_persen / 100.0)
        biaya_frosting = 15000.0 if "Premium" in self.__tipe_frosting else 8000.0
        harga_dasar = self.hpp + margin_nominal + biaya_frosting + self.BIAYA_BOX_EXCLUSIVE
        # Pembulatan ke ribuan terdekat
        return round(harga_dasar / 1000.0) * 1000.0

    def hitung_lama_simpan_hari(self) -> int:
        """Overriding: Cake berbasis dairy/frosting bertahan 3 hari dalam lemari pendingin."""
        return 3

    def get_instruksi_penyimpanan(self) -> str:
        return f"Simpan dalam chiller kulkas (suhu 4°C - 8°C). Hindari paparan panas langsung. Konsumsi dalam {self.hitung_lama_simpan_hari()} hari."

    def get_tipe_spesifikasi(self) -> str:
        return f"Diameter: {self.__diameter_cm} cm | Frosting: {self.__tipe_frosting} | Include Lilin & Pisau"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "diameter_cm": self.__diameter_cm,
            "tipe_frosting": self.__tipe_frosting
        })
        return data

