# ==============================================================================
# File: models/base_armada.py
# Deskripsi: Kelas Induk Abstrak (Base Class) untuk seluruh jenis Armada.
# Mengimplementasikan prinsip Encapsulation dengan access modifier (private,
# protected, public) serta metode getter dan setter yang aman.
# ==============================================================================

from abc import ABC, abstractmethod
from datetime import datetime
from typing import Dict, Any, List


class Armada(ABC):
    """
    Kelas Induk Abstrak yang merepresentasikan cetak biru (blueprint) Armada.
    
    Penerapan Konsep OOP:
    1. Abstraction: Menyediakan kerangka dasar yang wajib diimplementasikan 
       oleh kelas turunan (child class).
    2. Encapsulation:
       - Atribut Private (__): Enkapsulasi data sensitif seperti kapasitas maksimal,
         biaya dasar per km, dan total akumulasi jarak tempuh.
       - Atribut Protected (_): Atribut yang dapat diakses oleh kelas turunan
         seperti ID armada, nama kendaraan, lokasi saat ini, dan status operasional.
       - Getter & Setter: Validasi nilai masukan agar integritas data terjaga.
    """

    def __init__(self, id_armada: str, nama_kendaraan: str, kapasitas_maksimal_kg: float,
                 biaya_dasar_km: float, lokasi_awal: str = "Pusat Logistik Ketintang"):
        # Protected attributes: diakses oleh subclass
        self._id_armada: str = id_armada
        self._nama_kendaraan: str = nama_kendaraan
        self._lokasi_saat_ini: str = lokasi_awal
        self._status_operasional: str = "Tersedia"  # Pilihan: Tersedia, Bertugas, Pemeliharaan
        self._waktu_dibuat: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Private attributes: diisolasi penuh, hanya diakses melalui getter/setter
        self.__kapasitas_maksimal_kg: float = 0.0
        self.__biaya_dasar_km: float = 0.0
        self.__total_jarak_km: float = 0.0
        self.__riwayat_perjalanan: List[Dict[str, Any]] = []

        # Inisialisasi menggunakan setter ber-validasi
        self.set_kapasitas_maksimal_kg(kapasitas_maksimal_kg)
        self.set_biaya_dasar_km(biaya_dasar_km)

    # --------------------------------------------------------------------------
    # ENCAPSULATION: Getter & Setter Publik dengan Validasi Ketat
    # --------------------------------------------------------------------------

    # --- ID Armada (Read-only protected access) ---
    @property
    def id_armada(self) -> str:
        """Getter properti untuk ID armada."""
        return self._id_armada

    def get_id_armada(self) -> str:
        """Metode getter eksplisit untuk ID armada."""
        return self._id_armada

    # --- Nama Kendaraan ---
    @property
    def nama_kendaraan(self) -> str:
        """Getter properti untuk nama kendaraan."""
        return self._nama_kendaraan

    @nama_kendaraan.setter
    def nama_kendaraan(self, nilai: str):
        """Setter properti dengan validasi string tidak boleh kosong."""
        self.set_nama_kendaraan(nilai)

    def get_nama_kendaraan(self) -> str:
        return self._nama_kendaraan

    def set_nama_kendaraan(self, nilai: str) -> None:
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Nama kendaraan tidak boleh kosong dan harus berupa teks.")
        self._nama_kendaraan = nilai.strip()

    # --- Lokasi Saat Ini ---
    @property
    def lokasi_saat_ini(self) -> str:
        return self._lokasi_saat_ini

    def get_lokasi_saat_ini(self) -> str:
        return self._lokasi_saat_ini

    def set_lokasi_saat_ini(self, lokasi_baru: str) -> None:
        if not isinstance(lokasi_baru, str) or not lokasi_baru.strip():
            raise ValueError("Nama lokasi baru tidak valid.")
        self._lokasi_saat_ini = lokasi_baru.strip()

    # --- Status Operasional ---
    @property
    def status_operasional(self) -> str:
        return self._status_operasional

    def get_status_operasional(self) -> str:
        return self._status_operasional

    def set_status_operasional(self, status_baru: str) -> None:
        status_valid = ["Tersedia", "Bertugas", "Pemeliharaan"]
        if status_baru not in status_valid:
            raise ValueError(f"Status tidak valid! Pilihan: {', '.join(status_valid)}")
        self._status_operasional = status_baru

    # --- Kapasitas Maksimal (Private Attribute) ---
    @property
    def kapasitas_maksimal_kg(self) -> float:
        return self.__kapasitas_maksimal_kg

    def get_kapasitas_maksimal_kg(self) -> float:
        """Getter eksplisit untuk atribut privat __kapasitas_maksimal_kg."""
        return self.__kapasitas_maksimal_kg

    def set_kapasitas_maksimal_kg(self, nilai: float) -> None:
        """Setter eksplisit dengan validasi batas muatan positif (> 0)."""
        if not isinstance(nilai, (int, float)) or nilai <= 0:
            raise ValueError("Kapasitas maksimal harus berupa bilangan numerik lebih dari 0 kg.")
        self.__kapasitas_maksimal_kg = float(nilai)

    # --- Biaya Dasar per Km (Private Attribute) ---
    @property
    def biaya_dasar_km(self) -> float:
        return self.__biaya_dasar_km

    def get_biaya_dasar_km(self) -> float:
        """Getter eksplisit untuk atribut privat __biaya_dasar_km."""
        return self.__biaya_dasar_km

    def set_biaya_dasar_km(self, nilai: float) -> None:
        """Setter dengan validasi biaya tidak boleh negatif (>= 0)."""
        if not isinstance(nilai, (int, float)) or nilai < 0:
            raise ValueError("Biaya dasar per kilometer tidak boleh bernilai negatif.")
        self.__biaya_dasar_km = float(nilai)

    # --- Total Jarak Tempuh (Private Attribute) ---
    @property
    def total_jarak_km(self) -> float:
        return self.__total_jarak_km

    def get_total_jarak_km(self) -> float:
        """Getter eksplisit untuk atribut privat __total_jarak_km."""
        return self.__total_jarak_km

    def tambah_jarak_tempuh(self, jarak_km: float) -> None:
        """Menambah total jarak tempuh dengan akumulasi valid."""
        if not isinstance(jarak_km, (int, float)) or jarak_km < 0:
            raise ValueError("Nilai jarak tempuh yang ditambahkan harus positif.")
        self.__total_jarak_km += float(jarak_km)

    # --- Riwayat Perjalanan ---
    def get_riwayat_perjalanan(self) -> List[Dict[str, Any]]:
        """Mengembalikan salinan list riwayat perjalanan agar aman dari manipulasi luar."""
        return list(self.__riwayat_perjalanan)

    def catat_perjalanan(self, asal: str, tujuan: str, jarak_km: float, 
                         muatan_kg: float, biaya: float, emisi_kg: float) -> None:
        """Mencatat entri perjalanan baru ke dalam riwayat private armada."""
        entri = {
            "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "asal": asal,
            "tujuan": tujuan,
            "jarak_km": round(jarak_km, 2),
            "muatan_kg": round(muatan_kg, 2),
            "biaya_rp": round(biaya, 2),
            "emisi_kg_co2": round(emisi_kg, 3)
        }
        self.__riwayat_perjalanan.append(entri)
        self.tambah_jarak_tempuh(jarak_km)
        self._lokasi_saat_ini = tujuan

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Abstract Methods (Wajib di-override oleh kelas turunan)
    # --------------------------------------------------------------------------

    @abstractmethod
    def hitung_biaya_operasional(self, jarak_km: float, berat_kg: float) -> float:
        """
        Menghitung total biaya operasional perjalanan.
        Perilaku berbeda pada setiap jenis armada (Polymorphism - Method Overriding).
        """
        pass

    @abstractmethod
    def hitung_emisi_karbon(self, jarak_km: float, berat_kg: float) -> float:
        """
        Menghitung jejak karbon (kg CO2) yang dihasilkan dari perjalanan.
        Setiap subclass memiliki formula perhitungan ramah lingkungan yang spesifik.
        """
        pass

    @abstractmethod
    def estimasi_kecepatan_rata_rata(self) -> float:
        """Mengembalikan kecepatan rata-rata operasional dalam satuan km/jam."""
        pass

    @abstractmethod
    def get_tipe_armada(self) -> str:
        """Mengembalikan label jenis armada (misal: 'Kendaraan Listrik', 'Sepeda Kargo', dll)."""
        pass

    @abstractmethod
    def get_spesifikasi_ringkas(self) -> str:
        """Mengembalikan rincian informasi spesifikasi teknis khusus kendaraan."""
        pass

    # --------------------------------------------------------------------------
    # SERIALISASI DATA (Untuk persistensi file JSON)
    # --------------------------------------------------------------------------

    def to_dict(self) -> Dict[str, Any]:
        """Konversi objek armada ke format dictionary."""
        return {
            "tipe": self.get_tipe_armada(),
            "id_armada": self._id_armada,
            "nama_kendaraan": self._nama_kendaraan,
            "lokasi_saat_ini": self._lokasi_saat_ini,
            "status_operasional": self._status_operasional,
            "kapasitas_maksimal_kg": self.__kapasitas_maksimal_kg,
            "biaya_dasar_km": self.__biaya_dasar_km,
            "total_jarak_km": self.__total_jarak_km,
            "waktu_dibuat": self._waktu_dibuat,
            "riwayat_perjalanan": self.__riwayat_perjalanan
        }

