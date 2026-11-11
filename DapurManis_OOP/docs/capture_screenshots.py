# ==============================================================================
# File: docs/capture_screenshots.py
# Deskripsi: Menangkap tangkapan layar antarmuka Dapur Manis secara otomatis.
# ==============================================================================

import os
import sys
import time
from PIL import ImageGrab

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from gui.main_window import MainWindow


def capture_all():
    os.makedirs("docs/screenshots", exist_ok=True)
    app = MainWindow()
    app.update_idletasks()
    app.update()

    tabs = [
        ("pos", "docs/screenshots/01_kasir_pos.png"),
        ("pesanan", "docs/screenshots/02_antrean_dapur.png"),
        ("delivery", "docs/screenshots/03_rute_kurir_dijkstra.png"),
        ("inventory", "docs/screenshots/04_stok_resep_tree.png"),
        ("finance", "docs/screenshots/05_keuangan_ekspor.png")
    ]

    for tab_id, filepath in tabs:
        print(f"Menangkap: {tab_id} ...")
        app.ganti_tab(tab_id)
        app.update_idletasks()
        app.update()
        time.sleep(0.4)

        wx = app.winfo_rootx()
        wy = app.winfo_rooty()
        ww = app.winfo_width()
        wh = app.winfo_height()

        shot = ImageGrab.grab(bbox=(wx, wy, wx + ww, wy + wh))
        shot.save(filepath, "PNG")
        print(f"-> Saved: {filepath}")

    app.destroy()
    print("Selesai capture!")


if __name__ == "__main__":
    capture_all()

