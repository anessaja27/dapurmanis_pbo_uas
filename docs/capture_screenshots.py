# ==============================================================================
# File: docs/capture_screenshots.py
# Deskripsi: Script Otomatisasi Pengambilan Tangkapan Layar (Screenshots)
# Antarmuka Aplikasi EcoLogix UNESA untuk Dokumentasi Laporan Resmi UAS.
# ==============================================================================

import os
import sys
import time
from PIL import ImageGrab

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from gui.main_window import MainWindow


def capture_all_tabs():
    os.makedirs("docs/screenshots", exist_ok=True)

    app = MainWindow()
    app.update_idletasks()
    app.update()

    # Posisikan window di tengah layar dan fokus
    x = app.winfo_rootx()
    y = app.winfo_rooty()
    w = app.winfo_width()
    h = app.winfo_height()

    # Daftar tab yang akan diambil tangkapan layarnya
    tabs = [
        ("dashboard", "docs/screenshots/01_dashboard.png"),
        ("armada", "docs/screenshots/02_manajemen_armada.png"),
        ("dispatch", "docs/screenshots/03_dispatch_peta_dijkstra.png"),
        ("analitik", "docs/screenshots/04_analitik_tree_leaderboard.png")
    ]

    for tab_id, filepath in tabs:
        print(f"Menangkap tampilan tab: {tab_id} ...")
        app.ganti_tab(tab_id)
        app.update_idletasks()
        app.update()
        time.sleep(0.5)

        # Ambil koordinat tepat dari window
        wx = app.winfo_rootx()
        wy = app.winfo_rooty()
        ww = app.winfo_width()
        wh = app.winfo_height()

        bbox = (wx, wy, wx + ww, wy + wh)
        shot = ImageGrab.grab(bbox=bbox)
        shot.save(filepath, "PNG")
        print(f"-> Disimpan ke {filepath} ({shot.size})")

    app.destroy()
    print("Pengambilan screenshot selesai dengan sukses!")


if __name__ == "__main__":
    capture_all_tabs()

