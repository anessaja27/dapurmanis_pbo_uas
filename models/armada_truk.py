# ==============================================================================
# File: models/armada_truk.py
# Deskripsi: Subclass Armada untuk Truk Pengangkut Daur Ulang & Sampah Kampus.
# Mengimplementasikan prinsip Inheritance dan Polymorphism (Method Overriding).
# ==============================================================================

from typing import Dict, Any
from .base_armada import Armada


class TrukDaurUlang(Armada):
    """
    Kelas turunan (Child Class) yang merepresentasikan Truk Logistik Daur Ulang Kapasitas Besar.
    Dilengkapi sistem pemadat hidrolik (compactor) dan berbahan bakar ramah lingkungan Biodiesel B35.
    
    Penerapan Konsep OOP:
    1. Inheritance: Menurunkan logika dasar dari `Armada`.
    2. Encapsulation: Mengenkapsulasi spesifikasi mesin, konsumsi solar biodiesel,
       dan status unit hidrolik pemadat sampah.
    3. Polymorphism: Meng-override metode perhitungan biaya besar berbasis tonase,
       faktor emisi biodiesel, serta pembatasan rute jalan utama.
    """

    HARGA_BIODIESEL_PER_LITER: float = 14500.0  # Rp/liter (Biodiesel B35 Subsidi Kampus)
    FAKTOR_EMISI_BIODIESEL: float = 0.165       # kg CO2/km (30% lebih bersih dari solar murni)

    def __init__(self, id_armada: str, nama_kendaraan: str, kapasitas_maksimal_kg: float = 1200.0,
                 biaya_dasar_km: float = 4000.0, lokasi_awal: str = "TPST UNESA Ketintang",
                 konsumsi_liter_per_km: float = 0.20, ada_kompaktor: bool = True):
        # Memanggil konstruktor parent
        super().__init__(id_armada, nama_kendaraan, kapasitas_maksimal_kg, biaya_dasar_km, lokasi_awal)

        self.__konsumsi_liter_per_km: float = float(konsumsi_liter_per_km)
        self.__ada_kompaktor: bool = ada_kompaktor
        self.__kapasitas_terkompresi_faktor: float = 1.8 if ada_kompaktor else 1.0

    # --------------------------------------------------------------------------
    # Getter & Setter
    # --------------------------------------------------------------------------

    @property
    def konsumsi_liter_per_km(self) -> float:
        return self.__konsumsi_liter_per_km

    def get_konsumsi_liter_per_km(self) -> float:
        return self.__konsumsi_liter_per_km

    def set_konsumsi_liter_per_km(self, nilai: float) -> None:
        if nilai <= 0:
            raise ValueError("Konsumsi bahan bakar per km harus lebih dari 0.")
        self.__konsumsi_liter_per_km = float(nilai)

    @property
    def ada_kompaktor(self) -> bool:
        return self.__ada_kompaktor

    def get_ada_kompaktor(self) -> bool:
        return self.__ada_kompaktor

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Method Overriding
    # --------------------------------------------------------------------------

    def hitung_biaya_operasional(self, jarak_km: float, berat_kg: float) -> float:
        """
        Overriding: Biaya dihitung dari konsumsi solar Biodiesel B35, ditambah faktor 
        beban muatan berat dan biaya depresiasi mesin kompresor sampah.
        """
        liter_solar = jarak_km * self.__konsumsi_liter_per_km * (1.0 + (berat_kg / self.get_kapasitas_maksimal_kg()) * 0.25)
        biaya_bbm = liter_solar * self.HARGA_BIODIESEL_PER_LITER
        biaya_layanan = jarak_km * self.get_biaya_dasar_km()
        biaya_kompresi = 15000.0 if self.__ada_kompaktor and berat_kg > 100 else 0.0
        return round(biaya_bbm + biaya_layanan + biaya_kompresi, 2)

    def hitung_emisi_karbon(self, jarak_km: float, berat_kg: float) -> float:
        """
        Overriding: Truk menghasilkan jejak karbon berbasis konsumsi bahan bakar,
        namun formula menggunakan reduksi Biodiesel B35 hijau.
        """
        faktor_muatan = 1.0 + (berat_kg / self.get_kapasitas_maksimal_kg()) * 0.20
        return round(jarak_km * self.FAKTOR_EMISI_BIODIESEL * faktor_muatan, 3)

    def estimasi_kecepatan_rata_rata(self) -> float:
        """Overriding: Kecepatan manuver truk muatan di jalan lingkar kampus."""
        return 26.0  # km/jam

    def get_tipe_armada(self) -> str:
        return "Truk Daur Ulang (Heavy Duty)"

    def get_spesifikasi_ringkas(self) -> str:
        fitur = "Kompaktor Hidrolik" if self.__ada_kompaktor else "Bak Terbuka"
        return (f"Heavy Truck | B35 Biodiesel | Fitur: {fitur} | "
                f"Kapasitas: {self.get_kapasitas_maksimal_kg()} kg | Khusus Muatan Besar")

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "konsumsi_liter_per_km": self.__konsumsi_liter_per_km,
            "ada_kompaktor": self.__ada_kompaktor
        })
        return data

