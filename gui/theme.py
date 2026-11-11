# ==============================================================================
# File: gui/theme.py
# Deskripsi: Definisi Tema Desain Modern (Emerald & Slate Palette), Font,
# dan Styling Komponen Antarmuka Tkinter.
# ==============================================================================

import tkinter as tk
from tkinter import ttk

# Palet Warna Modern Eco-Campus
PRIMARY = "#059669"        # Emerald Green
PRIMARY_DARK = "#047857"   # Dark Emerald
PRIMARY_LIGHT = "#d1fae5"  # Mint Light
PRIMARY_HOVER = "#10b981"  # Bright Emerald

BG_MAIN = "#f8fafc"        # Slate Light Background
BG_CARD = "#ffffff"        # Pure White Card
BG_SIDEBAR = "#0f172a"     # Dark Slate Navy
BG_SIDEBAR_ACTIVE = "#1e293b" # Slate Active Item

TEXT_DARK = "#0f172a"      # High contrast dark text
TEXT_MUTED = "#64748b"     # Slate Gray Secondary Text
TEXT_LIGHT = "#f8fafc"     # White Text for Dark Background
BORDER_COLOR = "#e2e8f0"   # Light Gray Border

ACCENT_BLUE = "#2563eb"    # Blue
ACCENT_ORANGE = "#d97706"  # Amber Orange
ACCENT_RED = "#dc2626"     # Coral Red
ACCENT_PURPLE = "#7c3aed"  # Violet

FONT_FAMILY = "Segoe UI"


def terapkan_style(root: tk.Tk) -> None:
    """Mengonfigurasi style ttk global untuk seluruh jendela aplikasi."""
    root.configure(bg=BG_MAIN)
    style = ttk.Style(root)
    
    # Gunakan theme clam sebagai basis modern
    try:
        style.theme_use("clam")
    except Exception:
        pass

    # Styling Treeview (Tabel Data)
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
        foreground=[("selected", PRIMARY_DARK)]
    )

    style.configure(
        "Treeview.Heading",
        background="#f1f5f9",
        foreground=TEXT_DARK,
        font=(FONT_FAMILY, 9, "bold"),
        borderwidth=1,
        relief="flat"
    )
    style.map(
        "Treeview.Heading",
        background=[("active", "#e2e8f0")]
    )

    # Styling Combobox & Entry
    style.configure("TCombobox", padding=4, relief="flat", font=(FONT_FAMILY, 9))
    style.configure("TEntry", padding=4, relief="flat", font=(FONT_FAMILY, 9))

    # Styling Tombol Modern
    style.configure(
        "Primary.TButton",
        background=PRIMARY,
        foreground="white",
        font=(FONT_FAMILY, 9, "bold"),
        padding=(10, 6),
        borderwidth=0
    )
    style.map(
        "Primary.TButton",
        background=[("active", PRIMARY_DARK), ("disabled", "#cbd5e1")]
    )

