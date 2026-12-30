"""Layar menu awal (judul, cerita, cara bermain)."""
import tkinter as tk

from gui import tema
from gui.util import label, tombol

CARA_BERMAIN = [
    "Jelajahi ruangan: klik ruangan hijau di peta atau tombol pintu.",
    "Ambil barang lewat panel ruangan di sebelah kanan.",
    "Barang dipakai otomatis untuk membuka yang terkunci.",
    "Temukan Nota 1 dan Nota 2.",
    "Masukkan kode 6 digit di Ruang Tamu.",
]


def buat(root, sudah_mulai, mulai, ulang, keluar):
    frame = tk.Frame(root, bg=tema.BG)
    tengah = tk.Frame(frame, bg=tema.PANEL, padx=50, pady=36)
    tengah.place(relx=0.5, rely=0.5, anchor="center")

    label(tengah, "ESCAPE ROOM PUZZLE SIMULATOR", tema.FONT_JUDUL, tema.AKSEN).pack()
    label(tengah, "TERJEBAK DI RUMAH TERBENGKALAI", tema.FONT_SUB, tema.REDUP).pack(pady=(0, 18))
    label(tengah, "Anda terjebak di rumah terbengkalai. Cari jalan keluar!",
          tema.FONT_B).pack(pady=(0, 12))

    kotak = tk.Frame(tengah, bg=tema.PANEL2, padx=20, pady=14)
    kotak.pack(fill="x")
    label(kotak, "Cara bermain", tema.FONT_B, tema.AKSEN, tema.PANEL2).pack(anchor="w")
    for i, teks in enumerate(CARA_BERMAIN, 1):
        label(kotak, f"{i}. {teks}", bg=tema.PANEL2).pack(anchor="w")
    label(kotak, "\nBingung? Buka tab Hint di bawah layar permainan.",
          tema.FONT_KECIL, tema.REDUP, tema.PANEL2).pack(anchor="w")

    tombol_frame = tk.Frame(tengah, bg=tema.PANEL)
    tombol_frame.pack(pady=(22, 0))
    teks_mulai = "Lanjutkan Permainan" if sudah_mulai else "Mulai Permainan"
    tombol(tombol_frame, teks_mulai, mulai, tema.AKSEN, tema.BG).pack(side="left", padx=6)
    if sudah_mulai:
        tombol(tombol_frame, "Ulang dari Awal", ulang).pack(side="left", padx=6)
    tombol(tombol_frame, "Keluar", keluar, tema.MERAH).pack(side="left", padx=6)
    return frame
