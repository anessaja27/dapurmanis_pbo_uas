# ==============================================================================
# File: services/campus_graph.py
# Deskripsi: Implementasi Struktur Data Graph dan Algoritma Dijkstra
# untuk Navigasi Rute Cerdas Kampus UNESA (Ketintang & Sekitarnya).
# ==============================================================================

import heapq
from typing import Dict, List, Tuple, Optional, Any


class CampusGraph:
    """
    Kelas yang merepresentasikan Graf Jaringan Jalan & Lokasi Gedung Kampus UNESA.
    
    Penerapan OOP & Algoritma:
    - Graph Data Structure: Adjacency List merepresentasikan node (gedung) dan edge (jalan).
    - Dijkstra Algorithm: Menghitung jalur optimal dengan bobot jarak (km) dan filter 
      kelayakan tipe jalan sesuai jenis armada (Sepeda vs Listrik vs Truk).
    - Visual Coordinates: Menyimpan koordinat (x, y) setiap gedung untuk rendering canvas GUI.
    """

    def __init__(self):
        # Node metadata: {nama_gedung: {"id": str, "x": int, "y": int, "kategori": str}}
        self.nodes: Dict[str, Dict[str, Any]] = {}
        
        # Adjacency List: {asal: [(tujuan, jarak_km, tipe_jalan), ...]}
        self.adj_list: Dict[str, List[Tuple[str, float, str]]] = {}

        self._bangun_peta_unesa_default()

    def _bangun_peta_unesa_default(self) -> None:
        """Menginisialisasi simpul-simpul gedung ikonik UNESA Ketintang dan rute jalannya."""
        # 1. Daftarkan Simpul (Nodes) dengan koordinat kanvas visual
        lokasi_data = [
            ("Pusat Logistik Ketintang", 80, 180, "Depot"),
            ("Gedung K10 Vokasi (D4 MI)", 180, 80, "Fakultas"),
            ("Kantin & Food Court Vokasi", 270, 140, "Kantin"),
            ("Danau UNESA Ketintang", 200, 260, "Taman"),
            ("Gedung Rektorat UNESA", 380, 70, "Administrasi"),
            ("Perpustakaan Pusat", 400, 200, "Akademik"),
            ("Gedung Teknik FT", 310, 320, "Fakultas"),
            ("Asrama Mahasiswa", 520, 120, "Hunian"),
            ("TPST & Bank Sampah Terpadu", 500, 280, "Fasilitas Daur Ulang")
        ]

        for nama, x, y, kat in lokasi_data:
            self.tambah_gedung(nama, x, y, kat)

        # 2. Daftarkan Jalur (Edges) dua arah (bidirectional)
        # tipe_jalan: 'pedestrian' (khusus pejalan & sepeda), 'jalan_kampus' (sepeda & van listrik), 'jalan_utama' (semua termasuk truk)
        koneksi_jalan = [
            ("Pusat Logistik Ketintang", "Gedung K10 Vokasi (D4 MI)", 0.6, "jalan_kampus"),
            ("Pusat Logistik Ketintang", "Danau UNESA Ketintang", 0.8, "pedestrian"),
            ("Gedung K10 Vokasi (D4 MI)", "Kantin & Food Court Vokasi", 0.3, "pedestrian"),
            ("Gedung K10 Vokasi (D4 MI)", "Gedung Rektorat UNESA", 0.9, "jalan_utama"),
            ("Kantin & Food Court Vokasi", "Danau UNESA Ketintang", 0.5, "pedestrian"),
            ("Kantin & Food Court Vokasi", "Perpustakaan Pusat", 0.7, "jalan_kampus"),
            ("Danau UNESA Ketintang", "Gedung Teknik FT", 0.7, "jalan_kampus"),
            ("Gedung Rektorat UNESA", "Perpustakaan Pusat", 0.6, "jalan_utama"),
            ("Gedung Rektorat UNESA", "Asrama Mahasiswa", 1.2, "jalan_utama"),
            ("Perpustakaan Pusat", "Asrama Mahasiswa", 0.8, "jalan_kampus"),
            ("Perpustakaan Pusat", "TPST & Bank Sampah Terpadu", 0.9, "jalan_utama"),
            ("Gedung Teknik FT", "TPST & Bank Sampah Terpadu", 1.0, "jalan_utama"),
            ("Asrama Mahasiswa", "TPST & Bank Sampah Terpadu", 0.7, "jalan_utama")
        ]

        for u, v, w, tipe in koneksi_jalan:
            self.tambah_jalur(u, v, w, tipe)

    def tambah_gedung(self, nama: str, x: int, y: int, kategori: str) -> None:
        """Menambahkan titik lokasi gedung baru ke graf."""
        self.nodes[nama] = {"x": x, "y": y, "kategori": kategori}
        if nama not in self.adj_list:
            self.adj_list[nama] = []

    def tambah_jalur(self, u: str, v: str, jarak_km: float, tipe_jalan: str = "jalan_kampus") -> None:
        """Menambahkan jalan dua arah antar dua gedung."""
        if u not in self.adj_list:
            self.adj_list[u] = []
        if v not in self.adj_list:
            self.adj_list[v] = []

        self.adj_list[u].append((v, jarak_km, tipe_jalan))
        self.adj_list[v].append((u, jarak_km, tipe_jalan))

    def get_semua_lokasi(self) -> List[str]:
        """Mengembalikan daftar semua nama lokasi di peta kampus."""
        return sorted(list(self.nodes.keys()))

    def cek_kelayakan_jalan(self, tipe_jalan: str, tipe_armada: str) -> bool:
        """
        Validasi apakah jenis armada diizinkan melewati tipe jalan tertentu.
        - Truk Daur Ulang hanya boleh melewati 'jalan_utama' (karena ukuran besar & bobot berat).
        - Van Listrik dapat melalui 'jalan_utama' dan 'jalan_kampus'.
        - Sepeda Kargo dapat melalui 'jalan_kampus', 'jalan_utama', dan 'pedestrian'.
        """
        if "Truk" in tipe_armada:
            return tipe_jalan == "jalan_utama"
        elif "Listrik" in tipe_armada or "EV" in tipe_armada:
            return tipe_jalan in ["jalan_utama", "jalan_kampus"]
        elif "Sepeda" in tipe_armada:
            return True  # Sepeda bisa melalui semua jalur
        return True

    def dijkstra_rute_terpendek(self, asal: str, tujuan: str, 
                                tipe_armada: str = "Semua") -> Tuple[List[str], float]:
        """
        Algoritma Dijkstra untuk mencari rute terpendek dengan Priority Queue (Min-Heap).
        
        Returns:
            Tuple (path_lokasi: List[str], total_jarak_km: float)
        """
        if asal not in self.nodes or tujuan not in self.nodes:
            return ([], 0.0)

        if asal == tujuan:
            return ([asal], 0.0)

        # Min-heap queue: (jarak_kumulatif, current_node, path)
        antrean = [(0.0, asal, [asal])]
        jarak_terminimal: Dict[str, float] = {asal: 0.0}

        while antrean:
            jarak_skrg, node_skrg, path = heapq.heappop(antrean)

            if node_skrg == tujuan:
                return (path, round(jarak_skrg, 2))

            if jarak_skrg > jarak_terminimal.get(node_skrg, float('inf')):
                continue

            for tetangga, bobot, tipe_jalan in self.adj_list.get(node_skrg, []):
                # Filter kelayakan jalan untuk jenis armada
                if tipe_armada != "Semua" and not self.cek_kelayakan_jalan(tipe_jalan, tipe_armada):
                    continue

                jarak_baru = jarak_skrg + bobot
                if jarak_baru < jarak_terminimal.get(tetangga, float('inf')):
                    jarak_terminimal[tetangga] = jarak_baru
                    heapq.heappush(antrean, (jarak_baru, tetangga, path + [tetangga]))

        # Jika rute tidak ditemukan dengan filter jalan, fallback coba jalur alternatif
        if tipe_armada != "Semua":
            return self.dijkstra_rute_terpendek(asal, tujuan, "Semua")

        return ([], 0.0)

