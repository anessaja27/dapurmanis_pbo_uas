# ==============================================================================
# File: services/delivery_graph.py
# Deskripsi: Struktur Data Graph dan Algoritma Dijkstra + Haversine untuk Rute
# Pengiriman Kurir Dapur Manis sesuai Stored Function `fn_hitung_jarak_km` &
# `fn_hitung_ongkir` pada db_dapurmanis.
# ==============================================================================

import heapq
import math
from typing import Dict, List, Tuple, Any


class DeliveryGraph:
    """
    Kelas Graf yang memodelkan Jaringan Titik Antar Kurir Dapur Manis di Surabaya.
    
    Penerapan OOP & Algoritma:
    - Adjacency List: Menghubungkan titik toko, kampus, mall, dan area pelanggan.
    - Algoritma Dijkstra: Menghitung jarak terpendek di peta jalan.
    - Haversine & fn_hitung_ongkir: Sinkron dengan formula Stored Function BDL
      (ongkir dasar Rp 5.000 untuk <= 2 km, + Rp 2.500/km tambahan).
    """

    ONGKIR_DASAR: float = 5000.0
    JARAK_DASAR_KM: float = 2.0
    TARIF_PER_KM: float = 2500.0
    KECEPATAN_KURIR_KMH: float = 30.0

    def __init__(self):
        self.nodes: Dict[str, Dict[str, Any]] = {}
        self.adj_list: Dict[str, List[Tuple[str, float]]] = {}
        self._bangun_graf_surabaya()

    def _bangun_graf_surabaya(self) -> None:
        titik_antar = [
            ("Toko Dapur Manis (Ketintang)", 110, 160, "Pusat Toko", -7.3114000, 112.7289000),
            ("Kampus UNESA Ketintang", 190, 80, "Kampus", -7.3137000, 112.7267000),
            ("Royal Plaza Surabaya", 270, 140, "Pusat Belanja", -7.3087000, 112.7351000),
            ("Stasiun Wonokromo", 310, 240, "Transportasi", -7.3022000, 112.7385000),
            ("Taman Bungkul Darmo", 380, 70, "Pusat Kota", -7.2914000, 112.7398000),
            ("SUTOS (Surabaya Town Square)", 210, 260, "Mall & Kuliner", -7.2974000, 112.7261000),
            ("Kampus UNESA Lidah Wetan", 80, 310, "Kampus", -7.3009000, 112.6749000),
            ("Rungkut Sier", 500, 260, "Kawasan Hunian", -7.3264000, 112.7685000),
            ("Gubeng Grand City", 480, 110, "Perkantoran", -7.2623000, 112.7501000)
        ]

        for nama, x, y, tipe, lat, lng in titik_antar:
            self.nodes[nama] = {"x": x, "y": y, "tipe": tipe, "lat": lat, "lng": lng}
            self.adj_list[nama] = []

        koneksi = [
            ("Toko Dapur Manis (Ketintang)", "Kampus UNESA Ketintang", 0.8),
            ("Toko Dapur Manis (Ketintang)", "SUTOS (Surabaya Town Square)", 1.5),
            ("Toko Dapur Manis (Ketintang)", "Kampus UNESA Lidah Wetan", 5.8),
            ("Kampus UNESA Ketintang", "Royal Plaza Surabaya", 1.2),
            ("Royal Plaza Surabaya", "Stasiun Wonokromo", 0.9),
            ("Royal Plaza Surabaya", "Taman Bungkul Darmo", 2.1),
            ("Stasiun Wonokromo", "SUTOS (Surabaya Town Square)", 1.1),
            ("Stasiun Wonokromo", "Rungkut Sier", 3.5),
            ("Taman Bungkul Darmo", "Gubeng Grand City", 2.4),
            ("Royal Plaza Surabaya", "Gubeng Grand City", 3.8),
            ("SUTOS (Surabaya Town Square)", "Kampus UNESA Lidah Wetan", 5.2),
            ("Rungkut Sier", "Gubeng Grand City", 4.2)
        ]

        for u, v, w in koneksi:
            self.adj_list[u].append((v, w))
            self.adj_list[v].append((u, w))

    def get_daftar_lokasi(self) -> List[str]:
        return list(self.nodes.keys())

    @classmethod
    def hitung_jarak_haversine(cls, lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """Implementasi Python setara Stored Function `fn_hitung_jarak_km`."""
        r_earth = 6371.0
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = (math.sin(dlat / 2) ** 2 +
             math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
             (math.sin(dlon / 2) ** 2))
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return round(r_earth * c, 2)

    @classmethod
    def hitung_ongkir(cls, jarak_km: float) -> float:
        """Implementasi Python setara Stored Function `fn_hitung_ongkir`."""
        if jarak_km <= 0:
            return 0.0
        if jarak_km <= cls.JARAK_DASAR_KM:
            return cls.ONGKIR_DASAR
        tambahan_km = math.ceil(jarak_km - cls.JARAK_DASAR_KM)
        return cls.ONGKIR_DASAR + (tambahan_km * cls.TARIF_PER_KM)

    def dijkstra_rute_terdekat(self, asal: str, tujuan: str) -> Tuple[List[str], float, float, float]:
        """
        Algoritma Dijkstra mencari rute kurir terpendek.
        
        Returns:
            Tuple (path_lokasi, jarak_km, estimasi_menit, ongkos_kirim_rp)
        """
        if asal not in self.nodes or tujuan not in self.nodes:
            return ([], 0.0, 0.0, 0.0)

        if asal == tujuan:
            return ([asal], 0.0, 0.0, 0.0)

        antrean = [(0.0, asal, [asal])]
        jarak_min: Dict[str, float] = {asal: 0.0}

        while antrean:
            jarak_cur, node_cur, path = heapq.heappop(antrean)

            if node_cur == tujuan:
                estimasi_menit = round((jarak_cur / self.KECEPATAN_KURIR_KMH) * 60.0 + 5.0, 1)
                ongkir = self.hitung_ongkir(jarak_cur)
                return (path, round(jarak_cur, 2), estimasi_menit, ongkir)

            if jarak_cur > jarak_min.get(node_cur, float('inf')):
                continue

            for tetangga, bobot in self.adj_list.get(node_cur, []):
                jarak_baru = jarak_cur + bobot
                if jarak_baru < jarak_min.get(tetangga, float('inf')):
                    jarak_min[tetangga] = jarak_baru
                    heapq.heappush(antrean, (jarak_baru, tetangga, path + [tetangga]))

        return ([], 0.0, 0.0, 0.0)
