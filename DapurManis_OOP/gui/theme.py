# ==============================================================================
# File: gui/theme.py
# Deskripsi: Tema Desain Burgundy & Warm Cream Aesthetic untuk Dapur Manis.
# ==============================================================================

import tkinter as tk
from tkinter import ttk

# Palet Warna Khas Dapur Manis
PRIMARY = "#800020"          # Deep Burgundy
PRIMARY_DARK = "#4a0e17"     # Dark Wine Burgundy
PRIMARY_LIGHT = "#fbeae8"    # Soft Rose Blush
PRIMARY_HOVER = "#9b1131"    # Rich Cranberry

ACCENT_GOLD = "#d4af37"      # Warm Bakery Gold
ACCENT_BROWN = "#78350f"     # Baked Crust Brown
ACCENT_GREEN = "#15803d"     # Fresh Green

BG_MAIN = "#fff8f0"          # Warm Cream Background
BG_CARD = "#ffffff"          # Crisp White Card
BG_SIDEBAR = "#2a1518"       # Dark Espresso Burgundy
BORDER_COLOR = "#ebdcd0"     # Warm Muted Border

TEXT_DARK = "#2b1810"        # Dark Chocolate Espresso
TEXT_MUTED = "#7c6a62"       # Muted Warm Gray
TEXT_LIGHT = "#fff8f0"       # Light Cream Text

FONT_FAMILY = "Segoe UI"


def terapkan_style(root: tk.Tk) -> None:
    root.configure(bg=BG_MAIN)
    style = ttk.Style(root)
    try:
        style.theme_use("clam")
    except Exception:
        pass

    style.configure(
        "Treeview",
        background=BG_CARD,
        foreground=TEXT_DARK,
        fieldbackground=BG_CARD,
        rowheight=28,
        font=(FONT_FAMILY, 9),
        borderwidth=0
    )
    style.map(
        "Treeview",
        background=[("selected", PRIMARY_LIGHT)],
        foreground=[("selected", PRIMARY)]
    )

    style.configure(
        "Treeview.Heading",
        background="#f8eee4",
        foreground=TEXT_DARK,
        font=(FONT_FAMILY, 9, "bold"),
        borderwidth=1,
        relief="flat"
    )

    style.configure("TCombobox", padding=4, relief="flat", font=(FONT_FAMILY, 9))
    style.configure("TEntry", padding=4, relief="flat", font=(FONT_FAMILY, 9))

