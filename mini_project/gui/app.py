"""Escape Room Puzzle Simulator (GUI Tkinter) - pengatur perpindahan layar.

Jalankan dari folder mini_project:
    python -m gui
atau:
    python gui/app.py
"""
import importlib
import os
import sys

if __package__ in (None, ""):  # dijalankan langsung: python gui/app.py
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tkinter as tk
from tkinter import messagebox

from gui import layar_akhir, layar_awal, layar_game, tema
from services import project_service as ps

app = {"root": None, "layar": None, "sudah_mulai": False}


def ganti_layar(frame):
    if app["layar"] is not None:
        app["layar"].destroy()
    app["layar"] = frame
    frame.pack(fill="both", expand=True)


def ke_menu():
    ganti_layar(layar_awal.buat(app["root"], app["sudah_mulai"], mulai, ulang, keluar))


def mulai():
    if not app["sudah_mulai"]:
        app["sudah_mulai"] = True
        layar_game.pesan("Anda terbangun di sebuah kamar.")
    ganti_layar(layar_game.buat(app["root"], ke_menu, menang))


def ulang():
    importlib.reload(ps)  # muat ulang data game: barang, inventaris, riwayat, posisi
    layar_game.reset()
    app["sudah_mulai"] = False
    mulai()


def menang():
    ganti_layar(layar_akhir.buat(app["root"], ulang, keluar))


def keluar():
    if messagebox.askyesno("Keluar", "Yakin ingin keluar dari permainan?"):
        app["root"].destroy()


def main():
    root = tk.Tk()
    app["root"] = root
    root.title("Escape Room Puzzle Simulator")
    root.geometry("1220x800")
    root.minsize(1150, 760)
    tema.atur_style(root)
    root.protocol("WM_DELETE_WINDOW", keluar)
    ke_menu()
    root.mainloop()


if __name__ == "__main__":
    main()
