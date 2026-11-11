# ==============================================================================
# File: models/armada_listrik.py
# Deskripsi: Subclass Armada untuk Kendaraan Listrik (Electric Vehicle).
# Mengimplementasikan prinsip Inheritance dan Polymorphism (Method Overriding).
# ==============================================================================

from typing import Dict, Any
from .base_armada import Armada


class KendaraanListrik(Armada):
    """
    Kelas turunan (Child Class) yang merepresentasikan Mobil Van Listrik Ramah Lingkungan.
    
    Penerapan Konsep OOP:
    1. Inheritance: Mewarisi seluruh atribut dan metode dari kelas induk `Armada`.
    2. Encapsulation: Menambahkan atribut privat spesifik baterai (__persentase_baterai,
       __kapasitas_baterai_kwh, __konsumsi_kwh_per_km) dengan validasi.
    3. Polymorphism: Melakukan method overriding terhadap:
       - hitung_biaya_operasional()
       - hitung_emisi_karbon()
       - estimasi_kecepatan_rata_rata()
       - get_tipe_armada()
       - get_spesifikasi_ringkas()
    """

    TARIF_LISTRIK_PER_KWH: float = 1700.0  # Tarif listrik operasional kampus (Rp/kWh)
    FAKTOR_EMISI_LISTRIK_GRID: float = 0.025  # kg CO2/km (jauh lebih bersih dari diesel)

    def __init__(self, id_armada: str, nama_kendaraan: str, kapasitas_maksimal_kg: float,
                 biaya_dasar_km: float, lokasi_awal: str = "Pusat Logistik Ketintang",
                 kapasitas_baterai_kwh: float = 45.0, persentase_baterai: float = 100.0,
                 konsumsi_kwh_per_km: float = 0.18):
        # Memanggil konstruktor kelas induk
        super().__init__(id_armada, nama_kendaraan, kapasitas_maksimal_kg, biaya_dasar_km, lokasi_awal)

        # Enkapsulasi data spesifik kendaraan listrik
        self.__kapasitas_baterai_kwh: float = float(kapasitas_baterai_kwh)
        self.__konsumsi_kwh_per_km: float = float(konsumsi_kwh_per_km)
        self.__persentase_baterai: float = 100.0

        self.set_persentase_baterai(persentase_baterai)

    # --------------------------------------------------------------------------
    # Getter & Setter Spesifik Baterai
    # --------------------------------------------------------------------------

    @property
    def persentase_baterai(self) -> float:
        return self.__persentase_baterai

    def get_persentase_baterai(self) -> float:
        return self.__persentase_baterai

    def set_persentase_baterai(self, nilai: float) -> None:
        """Validasi nilai baterai harus berada pada rentang 0.0 - 100.0 %."""
        if not isinstance(nilai, (int, float)):
            raise ValueError("Nilai persentase baterai harus berupa angka.")
        if nilai < 0.0 or nilai > 100.0:
            raise ValueError("Persentase baterai harus berada dalam rentang 0% hingga 100%.")
        self.__persentase_baterai = float(nilai)

    @property
    def kapasitas_baterai_kwh(self) -> float:
        return self.__kapasitas_baterai_kwh

    def get_kapasitas_baterai_kwh(self) -> float:
        return self.__kapasitas_baterai_kwh

    def isi_daya(self, tambahan_persen: float = 100.0) -> None:
        """Metode untuk mengisi ulang daya baterai kendaraan."""
        if tambahan_persen <= 0:
            raise ValueError("Persentase pengisian daya harus bernilai positif.")
        self.__persentase_baterai = min(100.0, self.__persentase_baterai + tambahan_persen)

    def kurangi_baterai_karena_perjalanan(self, jarak_km: float) -> None:
        """Mengurangi daya baterai berdasarkan jarak tempuh."""
        kwh_terpakai = jarak_km * self.__konsumsi_kwh_per_km
        persen_terpakai = (kwh_terpakai / self.__kapasitas_baterai_kwh) * 100.0
        self.__persentase_baterai = max(0.0, self.__persentase_baterai - persen_terpakai)

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Method Overriding
    # --------------------------------------------------------------------------

    def hitung_biaya_operasional(self, jarak_km: float, berat_kg: float) -> float:
        """
        Overriding: Menghitung biaya berbasis konsumsi energi listrik per kWh
        ditambah biaya beban muatan proporsional.
        """
        kwh_dibutuhkan = jarak_km * self.__konsumsi_kwh_per_km * (1.0 + (berat_kg / self.get_kapasitas_maksimal_kg()) * 0.15)
        biaya_listrik = kwh_dibutuhkan * self.TARIF_LISTRIK_PER_KWH
        biaya_layanan = jarak_km * self.get_biaya_dasar_km()
        return round(biaya_listrik + biaya_layanan, 2)

    def hitung_emisi_karbon(self, jarak_km: float, berat_kg: float) -> float:
        """
        Overriding: Emisi emisi grid listrik sangat minim (0.025 kg CO2/km),
        menghasilkan reduksi emisi signifikan dibandingkan armada berbahan bakar fosil.
        """
        faktor_beban = 1.0 + (berat_kg / self.get_kapasitas_maksimal_kg()) * 0.1
        return round(jarak_km * self.FAKTOR_EMISI_LISTRIK_GRID * faktor_beban, 3)

    def estimasi_kecepatan_rata_rata(self) -> float:
        """Overriding: Kecepatan rata-rata operasional mobil van listrik di kampus."""
        return 35.0  # km/jam

    def get_tipe_armada(self) -> str:
        return "Kendaraan Listrik (EV)"

    def get_spesifikasi_ringkas(self) -> str:
        return (f"EV Van | Baterai: {self.__persentase_baterai:.1f}% ({self.__kapasitas_baterai_kwh} kWh) | "
                f"Kapasitas: {self.get_kapasitas_maksimal_kg()} kg | Ramah Lingkungan")

    def to_dict(self) -> Dict[str, Any]:
        data = super().to_dict()
        data.update({
            "persentase_baterai": self.__persentase_baterai,
            "kapasitas_baterai_kwh": self.__kapasitas_baterai_kwh,
            "konsumsi_kwh_per_km": self.__konsumsi_kwh_per_km
        })
        return data

