# ==============================================================================
# File: models/produk_donut.py
# Deskripsi: Subclass Produk Bakery untuk Donat Artisan Gourmet & Bomboloni.
# Mengimplementasikan Inheritance dan Polymorphism (Method Overriding).
# ==============================================================================

from typing import Dict, Any
from .base_produk import ProdukBakery


class DonatGourmet(ProdukBakery):
    """
    Kelas turunan yang merepresentasikan Donat Artisan Lembut & Bomboloni Isian.
    
    Penerapan Konsep OOP:
    1. Inheritance: Menurunkan cetak biru dasar dari `ProdukBakery`.
    2. Encapsulation: Mengenkapsulasi varian saus glaze dan isian filling.
    3. Polymorphism: Menyesuaikan harga dengan biaya garnish dan masa konsumsi harian.
    """

    def __init__(self, id_produk: str, nama_produk: str, hpp: float,
                 margin_persen: float = 35.0, stok_awal: int = 30,
                 glaze: str = "Classic Sugar Glaze", filling: str = "Tanpa Isian",
                 deskripsi: str = "", gambar_file: str = "donat_boston.jpg"):
        super().__init__(id_produk, nama_produk, "Donat Gourmet", hpp, margin_persen, stok_awal, deskripsi, gambar_file)

        self.__glaze: str = glaze
        self.__filling: str = filling

    @property
    def glaze(self) -> str:
        return self.__glaze

    @property
    def filling(self) -> str:
        return self.__filling

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Method Overriding
    # --------------------------------------------------------------------------

    def hitung_harga_jual(self) -> float:
        margin_nominal = self.hpp * (self.margin_persen / 100.0)
        biaya_filling = 3500.0 if self.__filling != "Tanpa Isian" else 1500.0
        harga_dasar = self.hpp + margin_nominal + biaya_filling
        return round(harga_dasar / 500.0) * 500.0

    def hitung_lama_simpan_hari(self) -> int:
        """Overriding: Donat artisan paling nikmat dikonsumsi di hari pembuatan (1 hari)."""
        return 1

    def get_instruksi_penyimpanan(self) -> str:
        return "Sangat disarankan dikonsumsi di hari yang sama. Simpan di wadah tertutup pada suhu ruang sejuk."

    def get_tipe_spesifikasi(self) -> str:
        return f"Glaze: {self.__glaze} | Filling: {self.__filling} | Soft Fluffy Brioche Dough"

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "glaze": self.__glaze,
            "filling": self.__filling
        })
        return data

