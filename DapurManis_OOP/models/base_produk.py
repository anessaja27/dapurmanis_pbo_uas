# ==============================================================================
# File: models/base_produk.py
# Deskripsi: Kelas Induk Abstrak (Base Class) untuk Produk Bakery Dapur Manis.
# Mengimplementasikan prinsip Encapsulation dengan access modifier (private,
# protected, public), validasi setter, serta dukungan multi-varian porsi
# (Slice, Half, Whole) sesuai tabel `produk` dan `varian_porsi` di db_dapurmanis.
# ==============================================================================

from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional


class ProdukBakery(ABC):
    """
    Kelas Induk Abstrak yang merepresentasikan cetak biru (blueprint) Produk Kue/Pastry.
    
    Penerapan Konsep OOP:
    1. Abstraction: Menyediakan kerangka dasar yang wajib diimplementasikan 
       oleh kelas turunan (child class).
    2. Encapsulation:
       - Atribut Private (__): Melindungi data rahasia seperti HPP (Harga Pokok Produksi),
         persentase margin keuntungan, jumlah stok, dan daftar varian porsi SKU.
       - Atribut Protected (_): Atribut umum yang diwarisi subclass seperti ID produk,
         nama kue, kategori, dan deskripsi.
       - Getter & Setter: Mencegah data tidak valid dengan Exception handling (ValueError).
    """

    def __init__(self, id_produk: str, nama_produk: str, kategori: str,
                 hpp: float, margin_persen: float = 40.0, stok_awal: int = 20,
                 deskripsi: str = "", gambar_file: str = "logo.png"):
        # Protected attributes: diakses oleh subclass
        self._id_produk: str = id_produk
        self._nama_produk: str = nama_produk
        self._kategori: str = kategori
        self._deskripsi: str = deskripsi
        self._gambar_file: str = gambar_file
        self._status_tersedia: bool = True

        # Private attributes: diisolasi penuh, hanya diakses melalui getter/setter
        self.__hpp: float = 0.0
        self.__margin_keuntungan_persen: float = 40.0
        self.__stok: int = 0
        self.__total_terjual: int = 0
        self.__varian_porsi: List[Dict[str, Any]] = []

        # Inisialisasi melalui setter ber-validasi
        self.set_hpp(hpp)
        self.set_margin_persen(margin_persen)
        self.set_stok(stok_awal)

    # --------------------------------------------------------------------------
    # ENCAPSULATION: Getter & Setter Publik dengan Validasi Ketat
    # --------------------------------------------------------------------------

    @property
    def id_produk(self) -> str:
        return self._id_produk

    @property
    def nama_produk(self) -> str:
        return self._nama_produk

    @property
    def kategori(self) -> str:
        return self._kategori

    @property
    def deskripsi(self) -> str:
        return self._deskripsi

    @property
    def gambar_file(self) -> str:
        return self._gambar_file

    @property
    def status_tersedia(self) -> bool:
        return self._status_tersedia and (self.get_stok() > 0)

    # --- HPP (Private Attribute) ---
    @property
    def hpp(self) -> float:
        return self.__hpp

    def get_hpp(self) -> float:
        return self.__hpp

    def set_hpp(self, nilai: float) -> None:
        if not isinstance(nilai, (int, float)) or nilai <= 0:
            raise ValueError("HPP (Harga Pokok Produksi) harus berupa bilangan positif > 0.")
        self.__hpp = float(nilai)

    # --- Margin Keuntungan Persen (Private Attribute) ---
    @property
    def margin_persen(self) -> float:
        return self.__margin_keuntungan_persen

    def get_margin_persen(self) -> float:
        return self.__margin_keuntungan_persen

    def set_margin_persen(self, nilai: float) -> None:
        if not isinstance(nilai, (int, float)) or nilai < 0:
            raise ValueError("Margin keuntungan persen tidak boleh bernilai negatif.")
        self.__margin_keuntungan_persen = float(nilai)

    # --- Stok Produk (Private Attribute) ---
    @property
    def stok(self) -> int:
        if self.__varian_porsi:
            return sum(int(v["stok"]) for v in self.__varian_porsi)
        return self.__stok

    def get_stok(self) -> int:
        return self.stok

    def set_stok(self, jumlah: int) -> None:
        if not isinstance(jumlah, int) or jumlah < 0:
            raise ValueError("Jumlah stok produk harus berupa bilangan bulat non-negatif (>= 0).")
        self.__stok = jumlah
        if self.__varian_porsi:
            self.__varian_porsi[0]["stok"] = jumlah

    def tambah_stok(self, jumlah: int, kode_porsi: Optional[str] = None) -> None:
        if jumlah <= 0:
            raise ValueError("Jumlah penambahan stok harus lebih dari 0.")
        if self.__varian_porsi:
            target = self.get_varian(kode_porsi) if kode_porsi else self.__varian_porsi[0]
            if target:
                target["stok"] += jumlah
                return
        self.__stok += jumlah

    def kurangi_stok(self, jumlah: int, kode_porsi: Optional[str] = None) -> None:
        """Mengurangi stok saat terjadi transaksi penjualan dengan validasi ketersediaan."""
        if jumlah <= 0:
            raise ValueError("Jumlah pengurangan stok harus bernilai positif.")
        if self.__varian_porsi:
            target = self.get_varian(kode_porsi) if kode_porsi else self.__varian_porsi[0]
            if target:
                if jumlah > target["stok"]:
                    raise ValueError(
                        f"Stok untuk '{self._nama_produk}' ({target['nama_porsi']}) tidak mencukupi! "
                        f"(Tersedia: {target['stok']}, Diminta: {jumlah})"
                    )
                target["stok"] -= jumlah
                self.__total_terjual += jumlah
                return
        if jumlah > self.__stok:
            raise ValueError(f"Stok untuk '{self._nama_produk}' tidak mencukupi! (Tersedia: {self.__stok}, Diminta: {jumlah})")
        self.__stok -= jumlah
        self.__total_terjual += jumlah

    @property
    def total_terjual(self) -> int:
        return self.__total_terjual

    # --- Varian Porsi (Slice, Half, Whole) ---
    def set_varian_porsi(self, daftar_varian: List[Dict[str, Any]]) -> None:
        """Mengatur daftar varian porsi SKU dari tabel varian_porsi."""
        self.__varian_porsi = list(daftar_varian)
        if self.__varian_porsi:
            self.__stok = int(self.__varian_porsi[0].get("stok", self.__stok))

    def get_varian_porsi(self) -> List[Dict[str, Any]]:
        """Mengembalikan salinan daftar varian porsi agar aman dari manipulasi luar."""
        if self.__varian_porsi:
            return [dict(v) for v in self.__varian_porsi]
        return [{
            "id_varian": 0,
            "kode_porsi": "slice",
            "nama_porsi": "Reguler / 1 Porsi",
            "keterangan_porsi": "Porsi standar",
            "icon_porsi": "🍰",
            "harga_modal": self.__hpp,
            "harga_jual": self.hitung_harga_jual(),
            "stok": self.__stok
        }]

    def get_varian(self, kode_porsi: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Mengambil data varian tertentu berdasarkan kode_porsi ('slice', 'half', 'whole')."""
        if not self.__varian_porsi:
            return None
        if kode_porsi:
            for v in self.__varian_porsi:
                if v["kode_porsi"].lower() == kode_porsi.lower() or v["nama_porsi"].lower() == kode_porsi.lower():
                    return v
        return self.__varian_porsi[0]

    # --------------------------------------------------------------------------
    # POLYMORPHISM: Abstract Methods (Wajib di-override oleh Subclass)
    # --------------------------------------------------------------------------

    @abstractmethod
    def hitung_harga_jual(self) -> float:
        """Menghitung harga jual ke konsumen berdasarkan formula biaya khusus setiap kategori kue."""
        pass

    @abstractmethod
    def hitung_lama_simpan_hari(self) -> int:
        """Mengembalikan masa kedaluwarsa atau daya tahan simpan produk dalam satuan hari."""
        pass

    @abstractmethod
    def get_instruksi_penyimpanan(self) -> str:
        """Mengembalikan rekomendasi SOP penanganan dan penyimpanan kue."""
        pass

    @abstractmethod
    def get_tipe_spesifikasi(self) -> str:
        """Mengembalikan ringkasan spesifikasi bahan unik kategori kue."""
        pass

    def to_dict(self) -> Dict[str, Any]:
        """Serialisasi objek produk ke format dictionary."""
        return {
            "id_produk": self._id_produk,
            "nama_produk": self._nama_produk,
            "kategori": self._kategori,
            "deskripsi": self._deskripsi,
            "gambar_file": self._gambar_file,
            "hpp": self.__hpp,
            "margin_persen": self.__margin_keuntungan_persen,
            "harga_jual": self.hitung_harga_jual(),
            "stok": self.get_stok(),
            "total_terjual": self.__total_terjual,
            "lama_simpan_hari": self.hitung_lama_simpan_hari(),
            "instruksi_simpan": self.get_instruksi_penyimpanan(),
            "varian_porsi": self.get_varian_porsi()
        }
