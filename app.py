# ==============================================================================
# PROYEK UJIAN AKHIR SEMESTER (UAS) PEMROGRAMAN BERORIENTASI OBYEK
# PROGRAM STUDI SARJANA TERAPAN (D4) MANAJEMEN INFORMATIKA - FAKULTAS VOKASI
# UNIVERSITAS NEGERI SURABAYA (UNESA) - GASAL 2025/2026
# ==============================================================================
# Judul Aplikasi: EcoLogix UNESA - Sistem Manajemen Logistik & Daur Ulang Kampus
#
# Tim Pengembang (Kelompok):
# 1. Dilla Angelina Damiri  - NIM: 25091397095
# 2. Rafael Maulana         - NIM: 25091397111
# 3. Andrasena Nugraha      - NIM: 25091397129
# ==============================================================================

import sys
import os

# Tambahkan direktori root proyek ke sys.path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from gui.main_window import MainWindow


def main():
    """Titik masuk utama eksekusi aplikasi EcoLogix UNESA."""
    print("=" * 70)
    print("Memulai Aplikasi EcoLogix UNESA...")
    print("D4 Manajemen Informatika - Fakultas Vokasi Universitas Negeri Surabaya")
    print("Kelompok:")
    print("1. Dilla Angelina Damiri (25091397095)")
    print("2. Rafael Maulana        (25091397111)")
    print("3. Andrasena Nugraha     (25091397129)")
    print("=" * 70)

    app = MainWindow()
    app.mainloop()


if __name__ == "__main__":
    main()

