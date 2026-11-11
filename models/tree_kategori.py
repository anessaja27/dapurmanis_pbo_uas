# ==============================================================================
# File: models/tree_kategori.py
# Deskripsi: Implementasi Struktur Data Tree untuk Taksonomi Hierarki 
# Kategori Limbah & Sumber Daya Daur Ulang Kampus UNESA.
# ==============================================================================

from typing import List, Optional, Dict, Any


class TreeNode:
    """
    Simpul (Node) pada pohon hierarki kategori limbah daur ulang.
    
    Penerapan OOP & Struktur Data:
    - Encapsulation: Menjaga relasi parent-child dan nilai ekonomi daur ulang.
    - Struktur Data Tree: Memodelkan klasifikasi kategori secara rekursif.
    """

    def __init__(self, kode: str, nama: str, deskripsi: str = "",
                 nilai_ekonomi_per_kg: float = 0.0, reduksi_karbon_per_kg: float = 0.5):
        self.kode: str = kode
        self.nama: str = nama
        self.deskripsi: str = deskripsi
        self.nilai_ekonomi_per_kg: float = float(nilai_ekonomi_per_kg)
        self.reduksi_karbon_per_kg: float = float(reduksi_karbon_per_kg)
        self.children: List['TreeNode'] = []
        self.parent: Optional['TreeNode'] = None

    def tambah_anak(self, child_node: 'TreeNode') -> 'TreeNode':
        """Menambahkan simpul anak (child node) ke pohon."""
        child_node.parent = self
        self.children.append(child_node)
        return child_node

    def is_leaf(self) -> bool:
        """Mengecek apakah simpul ini merupakan daun (leaf node / subkategori paling spesifik)."""
        return len(self.children) == 0

    def cari_simpul(self, target: str) -> Optional['TreeNode']:
        """
        Pencarian rekursif berdasarkan kode atau nama kategori (Depth-First Search pada Tree).
        """
        if self.kode.lower() == target.lower() or self.nama.lower() == target.lower():
            return self
        for child in self.children:
            hasil = child.cari_simpul(target)
            if hasil:
                return hasil
        return None

    def get_semua_leaf(self) -> List['TreeNode']:
        """Mengambil seluruh subkategori konkret (leaf nodes)."""
        leaves: List['TreeNode'] = []
        if self.is_leaf():
            leaves.append(self)
        else:
            for child in self.children:
                leaves.extend(child.get_semua_leaf())
        return leaves

    def traverse_preorder(self, indent_level: int = 0) -> List[str]:
        """Traversal Pre-Order mengembalikan representasi visual hierarki teks."""
        baris: List[str] = []
        prefix = "  " * indent_level + ("└── " if indent_level > 0 else "")
        info = f"{self.nama} [{self.kode}]"
        if self.nilai_ekonomi_per_kg > 0:
            info += f" - Nilai: Rp {self.nilai_ekonomi_per_kg:,.0f}/kg | Reduksi: {self.reduksi_karbon_per_kg} kg CO2/kg"
        baris.append(f"{prefix}{info}")
        for child in self.children:
            baris.extend(child.traverse_preorder(indent_level + 1))
        return baris

    def to_dict(self) -> Dict[str, Any]:
        """Konversi rekursif simpul tree ke format dictionary berjenjang."""
        return {
            "kode": self.kode,
            "nama": self.nama,
            "deskripsi": self.deskripsi,
            "nilai_ekonomi_per_kg": self.nilai_ekonomi_per_kg,
            "reduksi_karbon_per_kg": self.reduksi_karbon_per_kg,
            "children": [c.to_dict() for c in self.children]
        }


class KategoriLimbahTree:
    """
    Kelas Pengelola Pohon Kategori Limbah & Daur Ulang Kampus UNESA.
    """

    def __init__(self):
        self.root: TreeNode = self._bangun_pohon_standar()

    def _bangun_pohon_standar(self) -> TreeNode:
        """Membangun pohon hierarki limbah dan sumber daya kampus ramah lingkungan."""
        root = TreeNode("ROOT", "Taksonomi Sumber Daya Kampus Hijau UNESA", "Akar klasifikasi limbah")

        # 1. Cabang Organik
        c_organik = root.tambah_anak(TreeNode("ORG", "Limbah Organik Kampus", "Sampah sisa hayati mudah terurai"))
        c_organik.tambah_anak(TreeNode("ORG-01", "Sisa Makanan Kantin & Food Court", "Bahan baku biodigester & pupuk kompos cair", 1200.0, 0.45))
        c_organik.tambah_anak(TreeNode("ORG-02", "Dedaunan & Ranting Taman Rektorat", "Bahan baku pengomposan taman kampus", 800.0, 0.35))

        # 2. Cabang Anorganik Daur Ulang
        c_anorganik = root.tambah_anak(TreeNode("ANORG", "Limbah Anorganik Bernilai Ekonomis", "Material anorganik daur ulang bernilai jual"))
        c_anorganik.tambah_anak(TreeNode("ANORG-01", "Plastik PET (Botol & Gelas Mineral)", "Dicacah menjadi biji plastik daur ulang", 4500.0, 1.25))
        c_anorganik.tambah_anak(TreeNode("ANORG-02", "Kertas HVS & Kardus Arsip Fakultas", "Bahan daur ulang kertas kantor & modul kuliah", 3000.0, 0.90))
        c_anorganik.tambah_anak(TreeNode("ANORG-03", "Aluminium & Logam Ringan", "Dilebur kembali menjadi perkakas", 16000.0, 2.50))

        # 3. Cabang Limbah Khusus / B3 / E-Waste
        c_b3 = root.tambah_anak(TreeNode("B3", "Limbah Khusus & E-Waste Elektronik", "Membutuhkan penanganan keamanan bersertifikat"))
        c_b3.tambah_anak(TreeNode("B3-01", "E-Waste Komputer & Kabel Lab MI", "Komponen PCB, PSU, dan monitor rusak lab D4 MI", 12000.0, 3.10))
        c_b3.tambah_anak(TreeNode("B3-02", "Baterai Kering & Aki Lithium", "Bahan kimia berbahaya yang harus dinetralkan", 8000.0, 2.80))

        return root

    def get_daftar_kategori_pilihan(self) -> List[str]:
        """Mengambil nama-nama leaf node untuk dropdown pilihan input pada form GUI."""
        leaves = self.root.get_semua_leaf()
        return [f"{leaf.nama} ({leaf.kode})" for leaf in leaves]

    def cari_detail_kategori(self, nama_atau_kode: str) -> Optional[TreeNode]:
        """Mencari objek TreeNode berdasarkan nama atau kode."""
        # Bersihkan string jika berformat "Nama (KODE)"
        bersih = nama_atau_kode.split("(")[-1].replace(")", "").strip()
        hasil = self.root.cari_simpul(bersih)
        if not hasil:
            hasil = self.root.cari_simpul(nama_atau_kode.strip())
        return hasil

