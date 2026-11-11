# ==============================================================================
# File: models/layanan.py
# Deskripsi: Hierarki Kelas Permintaan Layanan Logistik & Pengangkutan Kampus.
# Menerapkan Abstraction, Encapsulation, Inheritance, dan Polymorphism.
# ==============================================================================

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, Any


class PermintaanLayanan(ABC):
    """
    Kelas Induk Abstrak untuk Permintaan Layanan Pengangkutan.
    
    Penerapan Konsep OOP:
    - Encapsulation: Mengisolasi data sensitif seperti berat paket, titik asal,
      titik tujuan, tarif layanan, dan status tugas.
    - Inheritance: Diturunkan ke PermintaanReguler, PermintaanExpress, dan PermintaanKhususB3.
    - Polymorphism: hitung_total_tarif() dan get_instruksi_penanganan() memiliki
      perilaku spesifik di masing-masing kelas turunan.
    """

    def __init__(self, id_layanan: str, nama_pengirim: str, asal: str, tujuan: str,
                 berat_muatan_kg: float, deskripsi_barang: str, kategori_sampah: str):
        self._id_layanan: str = id_layanan
        self._nama_pengirim: str = nama_pengirim
        self._asal: str = asal
        self._tujuan: str = tujuan
        self._deskripsi_barang: str = deskripsi_barang
        self._kategori_sampah: str = kategori_sampah
        self._status: str = "Menunggu Dispatch"  # Menunggu Dispatch, Dalam Pengiriman, Selesai, Dibatalkan
        self._waktu_permintaan: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Private attributes
        self.__berat_muatan_kg: float = 0.0
        self.__armada_assigned: str = "-"
        self.__biaya_akhir: float = 0.0

        self.set_berat_muatan_kg(berat_muatan_kg)

    # --------------------------------------------------------------------------
    # Encapsulation: Getter & Setter
    # --------------------------------------------------------------------------

    @property
    def id_layanan(self) -> str:
        return self._id_layanan

    @property
    def nama_pengirim(self) -> str:
        return self._nama_pengirim

    @property
    def asal(self) -> str:
        return self._asal

    @property
    def tujuan(self) -> str:
        return self._tujuan

    @property
    def deskripsi_barang(self) -> str:
        return self._deskripsi_barang

    @property
    def kategori_sampah(self) -> str:
        return self._kategori_sampah

    @property
    def status(self) -> str:
        return self._status

    def set_status(self, status_baru: str) -> None:
        status_valid = ["Menunggu Dispatch", "Dalam Pengiriman", "Selesai", "Dibatalkan"]
        if status_baru not in status_valid:
            raise ValueError(f"Status tidak valid: {status_baru}")
        self._status = status_baru

    @property
    def berat_muatan_kg(self) -> float:
        return self.__berat_muatan_kg

    def get_berat_muatan_kg(self) -> float:
        return self.__berat_muatan_kg

    def set_berat_muatan_kg(self, nilai: float) -> None:
        if not isinstance(nilai, (int, float)) or nilai <= 0:
            raise ValueError("Berat muatan harus berupa angka positif lebih dari 0 kg.")
        self.__berat_muatan_kg = float(nilai)

    @property
    def armada_assigned(self) -> str:
        return self.__armada_assigned

    def set_armada_assigned(self, id_armada: str) -> None:
        self.__armada_assigned = id_armada

    @property
    def biaya_akhir(self) -> float:
        return self.__biaya_akhir

    def set_biaya_akhir(self, biaya: float) -> None:
        if biaya < 0:
            raise ValueError("Biaya akhir tidak boleh negatif.")
        self.__biaya_akhir = float(biaya)

    # --------------------------------------------------------------------------
    # Polymorphism: Abstract Methods
    # --------------------------------------------------------------------------

    @abstractmethod
    def hitung_total_tarif(self, jarak_km: float, biaya_dasar_armada: float) -> float:
        """Menghitung tarif akhir layanan berdasarkan jenis prioritas dan kompleksitas."""
        pass

    @abstractmethod
    def get_instruksi_penanganan(self) -> str:
        """Mengembalikan instruksi SOP penanganan muatan selama pengangkutan."""
        pass

    @abstractmethod
    def get_tipe_layanan(self) -> str:
        """Nama kategori layanan."""
        pass

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id_layanan": self._id_layanan,
            "tipe_layanan": self.get_tipe_layanan(),
            "nama_pengirim": self._nama_pengirim,
            "asal": self._asal,
            "tujuan": self._tujuan,
            "berat_muatan_kg": self.__berat_muatan_kg,
            "deskripsi_barang": self._deskripsi_barang,
            "kategori_sampah": self._kategori_sampah,
            "status": self._status,
            "armada_assigned": self.__armada_assigned,
            "biaya_akhir": self.__biaya_akhir,
            "waktu_permintaan": self._waktu_permintaan,
            "instruksi_penanganan": self.get_instruksi_penanganan()
        }


# ==============================================================================
# SUBCLASSES DARI PERMINTAAN LAYANAN (Inheritance & Polymorphism)
# ==============================================================================

class PermintaanReguler(PermintaanLayanan):
    """Layanan logistik reguler standar dengan tarif ekonomis kampus."""

    def hitung_total_tarif(self, jarak_km: float, biaya_dasar_armada: float) -> float:
        tarif_dasar = jarak_km * biaya_dasar_armada
        biaya_penanganan = self.get_berat_muatan_kg() * 200.0
        return round(tarif_dasar + biaya_penanganan, 2)

    def get_instruksi_penanganan(self) -> str:
        return "Penanganan Standar: Pastikan muatan tertata rapi dan terikat aman."

    def get_tipe_layanan(self) -> str:
        return "Reguler"


class PermintaanExpress(PermintaanLayanan):
    """Layanan kilat prioritas tinggi (dokumen ujian, sampel riset lab mendesak)."""

    def __init__(self, id_layanan: str, nama_pengirim: str, asal: str, tujuan: str,
                 berat_muatan_kg: float, deskripsi_barang: str, kategori_sampah: str,
                 garansi_menit: int = 20):
        super().__init__(id_layanan, nama_pengirim, asal, tujuan, berat_muatan_kg, deskripsi_barang, kategori_sampah)
        self.__garansi_menit: int = garansi_menit

    def hitung_total_tarif(self, jarak_km: float, biaya_dasar_armada: float) -> float:
        # Multiplier 1.4x untuk prioritas kilat
        tarif_dasar = jarak_km * biaya_dasar_armada * 1.4
        biaya_prioritas = 5000.0 + (self.get_berat_muatan_kg() * 350.0)
        return round(tarif_dasar + biaya_prioritas, 2)

    def get_instruksi_penanganan(self) -> str:
        return f"PRIORITAS TINGGI (Garansi {self.__garansi_menit} Menit): Antarkan langsung tanpa jeda transit."

    def get_tipe_layanan(self) -> str:
        return "Express Prioritas"


class PermintaanKhususB3(PermintaanLayanan):
    """Layanan pengangkutan khusus Limbah B3 / E-Waste Elektronik Lab Komputer."""

    def __init__(self, id_layanan: str, nama_pengirim: str, asal: str, tujuan: str,
                 berat_muatan_kg: float, deskripsi_barang: str, kategori_sampah: str,
                 tingkat_bahaya: str = "Sedang"):
        super().__init__(id_layanan, nama_pengirim, asal, tujuan, berat_muatan_kg, deskripsi_barang, kategori_sampah)
        self.__tingkat_bahaya: str = tingkat_bahaya

    def hitung_total_tarif(self, jarak_km: float, biaya_dasar_armada: float) -> float:
        # Penanganan khusus dengan biaya pengamanan safety dan kontainer tertutup
        tarif_dasar = jarak_km * biaya_dasar_armada * 1.2
        biaya_safety_box = 12000.0
        biaya_risiko = self.get_berat_muatan_kg() * 600.0
        return round(tarif_dasar + biaya_safety_box + biaya_risiko, 2)

    def get_instruksi_penanganan(self) -> str:
        return (f"BAHAYA B3 / E-WASTE (Level: {self.__tingkat_bahaya}): Gunakan sarung tangan pelindung, "
                f"tempatkan di kontainer tahan bocor & antarkan langsung ke TPST B3.")

    def get_tipe_layanan(self) -> str:
        return "Khusus B3 / E-Waste"

