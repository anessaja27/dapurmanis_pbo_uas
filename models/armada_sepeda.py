# ==============================================================================
# File: models/armada_sepeda.py
# Deskripsi: Subclass Armada untuk Sepeda Kargo Kampus (Cargo Bike).
# Mengimplementasikan prinsip Inheritance dan Polymorphism (Method Overriding).
# ==============================================================================

from typing import Dict, Any
from .base_armada import Armada


class SepedaKargo(Armada):
    """
    Kelas turunan (Child Class) yang merepresentasikan Sepeda Kargo Ramah Lingkungan.
    Dirancang khusus untuk pengantaran dokumen, surat dinas, dan paket kecil 
    antar gedung fakultas melalui jalur pedestrian kampus yang bebas polusi.
    
    Penerapan Konsep OOP:
    1. Inheritance: Mewarisi fungsi dan struktur kelas induk `Armada`.
    2. Encapsulation: Menjaga integritas data fitur pedal assist listrik (__bantuan_listrik)
       dan bonus insentif kurir mahasiswa (__insentif_gowes_per_km).
    3. Polymorphism: Meng-override metode perhitungan biaya, emisi 0 kg CO2 murni,
       dan kecepatan rata-rata.
    """

    def __init__(self, id_armada: str, nama_kendaraan: str, kapasitas_maksimal_kg: float = 40.0,
                 biaya_dasar_km: float = 1500.0, lokasi_awal: str = "Gedung Vokasi K10",
                 bantuan_listrik: bool = True, insentif_gowes_per_km: float = 2000.0):
        # Memanggil konstruktor parent Armada
        super().__init__(id_armada, nama_kendaraan, kapasitas_maksimal_kg, biaya_dasar_km, lokasi_awal)

        self.__bantuan_listrik: bool = bantuan_listrik
        self.__insentif_gowes_per_km: float = float(insentif_gowes_per_km)

    # --------------------------------------------------------------------------
    # Getter & Setter
    # --------------------------------------------------------------------------

    @property
    def bantuan_listrik(self) -> bool:
        return self.__bantuan_listrik

    def get_bantuan_listrik(self) -> bool:
        return self.__bantuan_listrik

    def set_bantuan_listrik(self, status: bool) -> None:
        if not isinstance(status, bool):
            raise ValueError("Status bantuan listrik harus berupa boolean (True/False).")
        self.__bantuan_listrik = status

    @property
    def insentif_gowes_per_km(self) -> float:
        return self.__insentif_gowes_per_km

    def get_insentif_gowes_per_km(self) -> float:
        return self.__insentif_gowes_per_km

    def set_insentif_gowes_per_km(self, nilai: float) -> None:
        if nilai < 0:
            raise ValueError("Insentif kurir tidak boleh negatif.")
        self.__insentif_gowes_per_km = float(nilai)

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Method Overriding
    # --------------------------------------------------------------------------

    def hitung_biaya_operasional(self, jarak_km: float, berat_kg: float) -> float:
        """
        Overriding: Biaya operasional sepeda berbasis insentif kurir mahasiswa + pemeliharaan rantai/ban.
        Sangat ekonomis dan memberdayakan mahasiswa kampus.
        """
        biaya_insentif = jarak_km * self.__insentif_gowes_per_km
        biaya_perawatan = jarak_km * self.get_biaya_dasar_km()
        biaya_beban = (berat_kg / self.get_kapasitas_maksimal_kg()) * 500.0
        return round(biaya_insentif + biaya_perawatan + biaya_beban, 2)

    def hitung_emisi_karbon(self, jarak_km: float, berat_kg: float) -> float:
        """
        Overriding: Emisi karbon adalah MUTLAK 0.000 kg CO2 (Zero Emission)
        karena menggunakan tenaga kayuh ramah lingkungan.
        """
        return 0.0

    def estimasi_kecepatan_rata_rata(self) -> float:
        """Overriding: Kecepatan sepeda santai di pedestrian kampus."""
        return 18.0 if self.__bantuan_listrik else 14.0  # km/jam

    def get_tipe_armada(self) -> str:
        return "Sepeda Kargo Kampus"

    def get_spesifikasi_ringkas(self) -> str:
        tipe_pedal = "E-Pedal Assist" if self.__bantuan_listrik else "Manual Kayuh"
        return (f"Cargo Bike | {tipe_pedal} | Emisi: 0.0 kg CO2 (Zero Emission) | "
                f"Kapasitas: {self.get_kapasitas_maksimal_kg()} kg | Jalur Pedestrian")

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "bantuan_listrik": self.__bantuan_listrik,
            "insentif_gowes_per_km": self.__insentif_gowes_per_km
        })
        return data

