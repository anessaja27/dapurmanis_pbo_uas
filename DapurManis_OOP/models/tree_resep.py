# ==============================================================================
# File: models/tree_resep.py
# Deskripsi: Implementasi Struktur Data Tree untuk Taksonomi Bahan Baku & Resep
# Dapur Manis dengan Metode Traversal Pre-Order.
# ==============================================================================

from typing import List, Optional, Dict, Any


class ResepNode:
    """
    Simpul (Node) pada struktur data Tree Taksonomi Bahan Baku Bakery.
    
    Penerapan OOP & Struktur Data:
    - Encapsulation: Menjaga relasi parent-child dan nilai harga pokok bahan per gram.
    - Struktur Data Tree: Memodelkan klasifikasi bahan baku bakery secara rekursif.
    """

    def __init__(self, kode: str, nama: str, biaya_per_gram_rp: float = 0.0,
                 suplier: str = "Pemasok Lokal Surabaya", stok_kg: float = 50.0):
        self.kode: str = kode
        self.nama: str = nama
        self.biaya_per_gram_rp: float = float(biaya_per_gram_rp)
        self.suplier: str = suplier
        self.stok_kg: float = float(stok_kg)
        self.children: List['ResepNode'] = []
        self.parent: Optional['ResepNode'] = None

    def tambah_anak(self, child_node: 'ResepNode') -> 'ResepNode':
        child_node.parent = self
        self.children.append(child_node)
        return child_node

    def is_leaf(self) -> bool:
        return len(self.children) == 0

    def cari_simpul(self, target: str) -> Optional['ResepNode']:
        if self.kode.lower() == target.lower() or self.nama.lower() == target.lower():
            return self
        for child in self.children:
            hasil = child.cari_simpul(target)
            if hasil:
                return hasil
        return None

    def traverse_preorder(self, indent_level: int = 0) -> List[str]:
        """Traversal Pre-Order menghasilkan visualisasi teks berjenjang."""
        baris: List[str] = []
        prefix = "  " * indent_level + ("└── " if indent_level > 0 else "")
        info = f"{self.nama} [{self.kode}]"
        if self.biaya_per_gram_rp > 0:
            info += f" - Rp {self.biaya_per_gram_rp:,.1f}/g | Stok: {self.stok_kg:.1f} kg ({self.suplier})"
        baris.append(f"{prefix}{info}")
        for child in self.children:
            baris.extend(child.traverse_preorder(indent_level + 1))
        return baris

    def to_dict(self) -> Dict[str, Any]:
        return {
            "kode": self.kode,
            "nama": self.nama,
            "biaya_per_gram_rp": self.biaya_per_gram_rp,
            "suplier": self.suplier,
            "stok_kg": self.stok_kg,
            "children": [c.to_dict() for c in self.children]
        }


class ResepBahanTree:
    """Kelas Pengelola Pohon Taksonomi Bahan Baku & Resep Dapur Manis."""

    def __init__(self):
        self.root: ResepNode = self._bangun_pohon_standar()

    def _bangun_pohon_standar(self) -> ResepNode:
        root = ResepNode("ROOT", "Taksonomi Bahan Baku & Formula Resep Dapur Manis", 0.0)

        # 1. Cabang Tepung & Gandum
        c_tepung = root.tambah_anak(ResepNode("TPG", "Tepung Gandum Terigu", 0.0))
        c_tepung.tambah_anak(ResepNode("TPG-01", "Tepung Protein Tinggi (Cakra Emas)", 18.0, "Bogasari", 120.0))
        c_tepung.tambah_anak(ResepNode("TPG-02", "Tepung Protein Rendah (Kunci Biru)", 15.0, "Bogasari", 80.0))

        # 2. Cabang Dairy & Mentega
        c_dairy = root.tambah_anak(ResepNode("DRY", "Dairy, Butter & Keju", 0.0))
        c_dairy.tambah_anak(ResepNode("DRY-01", "French Butter Sheet Elle & Vire", 145.0, "Importir Prancis", 45.0))
        c_dairy.tambah_anak(ResepNode("DRY-02", "Cream Cheese Anchor New Zealand", 120.0, "Fonterra NZ", 60.0))
        c_dairy.tambah_anak(ResepNode("DRY-03", "Whipping Cream Dairy Anchor", 85.0, "Fonterra NZ", 35.0))

        # 3. Cabang Pemanis & Topping Gourmet
        c_top = root.tambah_anak(ResepNode("TOP", "Pemanis & Topping Cokelat Gourmet", 0.0))
        c_top.tambah_anak(ResepNode("TOP-01", "Belgian Dark Chocolate Callebaut 70%", 210.0, "Barry Callebaut", 25.0))
        c_top.tambah_anak(ResepNode("TOP-02", "Matcha Powder Uji Kyoto", 350.0, "Kyoto Tea Co.", 10.0))
        c_top.tambah_anak(ResepNode("TOP-03", "Buah Strawberry & Berry Segar", 75.0, "Kebun Malino", 20.0))

        return root

