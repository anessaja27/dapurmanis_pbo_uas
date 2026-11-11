# ==============================================================================
# File: services/delivery_graph.py
# Deskripsi: Struktur Data Graph dan Algoritma Dijkstra untuk Rute Pengiriman
# Kurir Toko Dapur Manis di Surabaya dan Sekitarnya.
# ==============================================================================

import heapq
from typing import Dict, List, Tuple, Any


class DeliveryGraph:
    """
    Kelas Graf yang memodelkan Jaringan Titik Antar Kurir Dapur Manis di Surabaya.
    
    Penerapan OOP & Algoritma:
    - Adjacency List: Menghubungkan titik toko, kampus, mall, dan area pelanggan.
    - Algoritma Dijkstra: Menghitung jarak terpendek dan mengestimasi ongkos kirim.
    - Koordinat Kanvas: Untuk visualisasi interaktif pada GUI Tkinter.
    """

    TARIF_ONGKIR_PER_KM: float = 2500.0  # Rp/km
    KECEPATAN_KURIR_KMH: float = 30.0   # km/jam rata-rata motor kurir

    def __init__(self):
        self.nodes: Dict[str, Dict[str, Any]] = {}
        self.adj_list: Dict[str, List[Tuple[str, float]]] = {}
        self._bangun_graf_surabaya()

    def _bangun_graf_surabaya(self) -> None:
        titik_antar = [
            ("Toko Dapur Manis (Ketintang)", 110, 160, "Pusat Toko"),
            ("Kampus UNESA Ketintang", 190, 80, "Kampus"),
            ("Royal Plaza Surabaya", 270, 140, "Pusat Belanja"),
            ("Stasiun Wonokromo", 310, 240, "Transportasi"),
            ("Taman Bungkul Darmo", 380, 70, "Pusat Kota"),
            ("SUTOS (Surabaya Town Square)", 210, 260, "Mall & Kuliner"),
            ("Kampus UNESA Lidah Wetan", 80, 310, "Kampus"),
            ("Rungkut Sier", 500, 260, "Kawasan Hunian"),
            ("Gubeng Grand City", 480, 110, "Perkantoran")
        ]

        for nama, x, y, tipe in titik_antar:
            self.nodes[nama] = {"x": x, "y": y, "tipe": tipe}
            self.adj_list[nama] = []

        koneksi = [
            ("Toko Dapur Manis (Ketintang)", "Kampus UNESA Ketintang", 0.8),
            ("Toko Dapur Manis (Ketintang)", "SUTOS (Surabaya Town Square)", 1.5),
            ("Toko Dapur Manis (Ketintang)", "Kampus UNESA Lidah Wetan", 3.2),
            ("Kampus UNESA Ketintang", "Royal Plaza Surabaya", 1.2),
            ("Royal Plaza Surabaya", "Stasiun Wonokromo", 0.9),
            ("Royal Plaza Surabaya", "Taman Bungkul Darmo", 2.1),
            ("Stasiun Wonokromo", "SUTOS (Surabaya Town Square)", 1.1),
            ("Stasiun Wonokromo", "Rungkut Sier", 3.5),
            ("Taman Bungkul Darmo", "Gubeng Grand City", 2.4),
            ("Royal Plaza Surabaya", "Gubeng Grand City", 3.8),
            ("SUTOS (Surabaya Town Square)", "Kampus UNESA Lidah Wetan", 3.0),
            ("Rungkut Sier", "Gubeng Grand City", 4.2)
        ]

        for u, v, w in koneksi:
            self.adj_list[u].append((v, w))
            self.adj_list[v].append((u, w))

    def get_daftar_lokasi(self) -> List[str]:
        return list(self.nodes.keys())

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
                estimasi_menit = round((jarak_cur / self.KECEPATAN_KURIR_KMH) * 60.0 + 5.0, 1)  # +5 mnt packing
                ongkir = round(jarak_cur * self.TARIF_ONGKIR_PER_KM, 0)
                return (path, round(jarak_cur, 2), estimasi_menit, max(5000.0, ongkir))

            if jarak_cur > jarak_min.get(node_cur, float('inf')):
                continue

            for tetangga, bobot in self.adj_list.get(node_cur, []):
                jarak_baru = jarak_cur + bobot
                if jarak_baru < jarak_min.get(tetangga, float('inf')):
                    jarak_min[tetangga] = jarak_baru
                    heapq.heappush(antrean, (jarak_baru, tetangga, path + [tetangga]))

        return ([], 0.0, 0.0, 0.0)

