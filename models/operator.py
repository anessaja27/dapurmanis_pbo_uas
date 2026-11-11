# ==============================================================================
# File: models/operator.py
# Deskripsi: Kelas Operator / Driver Logistik Kampus Ramah Lingkungan.
# Menerapkan Encapsulation untuk mengelola statistik performa dan rating hijau.
# ==============================================================================

from typing import Dict, Any


class OperatorLogistik:
    """
    Kelas yang merepresentasikan Driver / Operator Pengangkutan Kampus.
    
    Penerapan Konsep OOP:
    - Encapsulation: Mengenkapsulasi akumulasi skor reputasi hijau (__rating_hijau),
      total perjalanan selesai (__total_trip), dan total emisi karbon yang berhasil dihemat (__karbon_dihemat_kg).
    """

    def __init__(self, id_operator: str, nama: str, nim_nip: str, kontak: str,
                 armada_keahlian: str = "Semua"):
        self._id_operator: str = id_operator
        self._nama: str = nama
        self._nim_nip: str = nim_nip
        self._kontak: str = kontak
        self._armada_keahlian: str = armada_keahlian
        self._status: str = "Tersedia"  # Tersedia, Dinas, Libur

        # Private performance statistics
        self.__rating_hijau: float = 4.8  # Skala 1.0 - 5.0
        self.__total_trip: int = 0
        self.__karbon_dihemat_kg: float = 0.0

    # --------------------------------------------------------------------------
    # Encapsulation: Getter & Setter
    # --------------------------------------------------------------------------

    @property
    def id_operator(self) -> str:
        return self._id_operator

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def status(self) -> str:
        return self._status

    def set_status(self, status_baru: str) -> None:
        self._status = status_baru

    @property
    def rating_hijau(self) -> float:
        return self.__rating_hijau

    @property
    def total_trip(self) -> int:
        return self.__total_trip

    @property
    def karbon_dihemat_kg(self) -> float:
        return self.__karbon_dihemat_kg

    def catat_trip_berhasil(self, karbon_dihemat: float, rating_baru: float = 5.0) -> None:
        """Memperbarui statistik performa driver setelah menyelesaikan pengantaran."""
        self.__total_trip += 1
        self.__karbon_dihemat_kg += max(0.0, karbon_dihemat)
        # Running average rating
        self.__rating_hijau = round((self.__rating_hijau * 0.8) + (rating_baru * 0.2), 2)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id_operator": self._id_operator,
            "nama": self._nama,
            "nim_nip": self._nim_nip,
            "kontak": self._kontak,
            "armada_keahlian": self._armada_keahlian,
            "status": self._status,
            "rating_hijau": self.__rating_hijau,
            "total_trip": self.__total_trip,
            "karbon_dihemat_kg": round(self.__karbon_dihemat_kg, 2)
        }

