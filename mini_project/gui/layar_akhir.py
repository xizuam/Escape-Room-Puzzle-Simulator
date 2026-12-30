"""Layar kemenangan + jurnal riwayat lengkap."""
import tkinter as tk

from gui import tema
from gui.layar_game import teks_riwayat
from gui.util import isi_teks, kotak_teks, label, tombol


def buat(root, main_lagi, keluar):
    frame = tk.Frame(root, bg=tema.BG)
    tengah = tk.Frame(frame, bg=tema.PANEL, padx=40, pady=30)
    tengah.place(relx=0.5, rely=0.5, anchor="center")

    label(tengah, "SELAMAT! KAMU BERHASIL KELUAR!", tema.FONT_JUDUL, tema.HIJAU).pack()
    label(tengah, "Pintu Utama terbuka. Kamu lolos dari rumah terbengkalai.",
          tema.FONT_SUB, tema.REDUP).pack(pady=(4, 16))

    label(tengah, "Jurnal Riwayat (Linked List)", tema.FONT_B, tema.AKSEN).pack(anchor="w")
    teks = kotak_teks(tengah, 14)
    teks.config(width=80, bg=tema.PANEL2)
    teks.pack(pady=(4, 0))
    isi_teks(teks, teks_riwayat())

    bawah = tk.Frame(tengah, bg=tema.PANEL)
    bawah.pack(pady=(18, 0))
    tombol(bawah, "Main Lagi", main_lagi, tema.AKSEN, tema.BG).pack(side="left", padx=6)
    tombol(bawah, "Keluar", keluar, tema.MERAH).pack(side="left", padx=6)
    return frame
