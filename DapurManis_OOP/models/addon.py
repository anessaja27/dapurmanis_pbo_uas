# ==============================================================================
# File: models/addon.py
# Deskripsi: Model Add-on Kue (Lilin, Topper, Kartu Ucapan, Box Hampers)
# sesuai tabel `addon_kue` di database db_dapurmanis.
# ==============================================================================

from typing import Dict, Any


class AddonKue:
    """
    Kelas yang merepresentasikan Add-on / Pelengkap Kue Dapur Manis.
    Mendukung Multi Add-on pada setiap item pesanan.
    """

    def __init__(self, id_addon: int, kode_addon: str, nama_addon: str,
                 icon_addon: str, harga_addon: float, is_gratis: bool = False,
                 stok_addon: int = 100):
        self._id_addon: int = int(id_addon)
        self._kode_addon: str = kode_addon
        self._nama_addon: str = nama_addon
        self._icon_addon: str = icon_addon

        self.__harga_addon: float = 0.0
        self.__is_gratis: bool = bool(is_gratis)
        self.__stok_addon: int = int(stok_addon)

        self.set_harga_addon(harga_addon)

    @property
    def id_addon(self) -> int:
        return self._id_addon

    @property
    def kode_addon(self) -> str:
        return self._kode_addon

    @property
    def nama_addon(self) -> str:
        return self._nama_addon

    @property
    def icon_addon(self) -> str:
        return self._icon_addon

    @property
    def harga_addon(self) -> float:
        return 0.0 if self.__is_gratis else self.__harga_addon

    def set_harga_addon(self, harga: float) -> None:
        if harga < 0:
            raise ValueError("Harga add-on tidak boleh negatif.")
        self.__harga_addon = float(harga)

    @property
    def is_gratis(self) -> bool:
        return self.__is_gratis or self.__harga_addon == 0.0

    @property
    def stok_addon(self) -> int:
        return self.__stok_addon

    def kurangi_stok(self, qty: int = 1) -> None:
        if qty <= 0:
            raise ValueError("Jumlah pengurangan stok add-on harus positif.")
        if qty > self.__stok_addon:
            raise ValueError(f"Stok add-on {self._nama_addon} tidak mencukupi.")
        self.__stok_addon -= qty

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id_addon": self._id_addon,
            "kode_addon": self._kode_addon,
            "nama_addon": self._nama_addon,
            "icon_addon": self._icon_addon,
            "harga_addon": self.harga_addon,
            "is_gratis": self.is_gratis,
            "stok_addon": self.__stok_addon
        }
