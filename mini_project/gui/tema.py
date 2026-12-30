"""Warna, font, dan gaya ttk untuk seluruh GUI."""
from tkinter import ttk

BG = "#14161c"
PANEL = "#1d2029"
PANEL2 = "#272b37"
GARIS = "#3a3f4d"
TEKS = "#e6e6e6"
REDUP = "#8a8f9c"
AKSEN = "#f2b544"
HIJAU = "#4fbf8f"
MERAH = "#e0605e"
BIRU = "#5aa9e6"

FONT = ("Segoe UI", 10)
FONT_KECIL = ("Segoe UI", 9)
FONT_B = ("Segoe UI", 10, "bold")
FONT_SUB = ("Segoe UI", 13, "bold")
FONT_JUDUL = ("Segoe UI", 26, "bold")


def campur(warna, ke="#ffffff", f=0.15):
    """Campur dua warna hex (dipakai untuk efek hover / warna gelap)."""
    a = [int(warna[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(ke[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * f):02x}" for x, y in zip(a, b))


def atur_style(root):
    root.configure(bg=BG)
    s = ttk.Style(root)
    s.theme_use("clam")
    s.configure("TNotebook", background=BG, borderwidth=0)
    s.configure("TNotebook.Tab", background=PANEL2, foreground=REDUP,
                padding=(14, 6), font=FONT_B, borderwidth=0)
    s.map("TNotebook.Tab", background=[("selected", PANEL)],
          foreground=[("selected", AKSEN)])
    s.configure("TCombobox", fieldbackground=PANEL2, background=PANEL2,
                foreground=TEKS, arrowcolor=TEKS, bordercolor=GARIS)
    s.map("TCombobox", fieldbackground=[("readonly", PANEL2)],
          foreground=[("readonly", TEKS)])
    root.option_add("*TCombobox*Listbox.background", PANEL2)
    root.option_add("*TCombobox*Listbox.foreground", TEKS)
    root.option_add("*TCombobox*Listbox.selectBackground", AKSEN)
