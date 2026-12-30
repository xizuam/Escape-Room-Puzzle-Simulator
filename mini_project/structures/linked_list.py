# Anggota 2 - Single Linked List (Riwayat)
from models.node import buat_node


def buat_riwayat():
  """Single Linked List untuk mencatat seluruh kronologi perjalanan pemain"""
  return {"head": None}


def tambah_riwayat(riwayat, catatan):
  """Menambahkan catatan aktivitas baru ke bagian paling akhir (append)"""
  node_baru = buat_node(catatan)
  if riwayat["head"] is None:
    riwayat["head"] = node_baru
    return

  sekarang = riwayat["head"]
  while sekarang["next"] is not None:
    sekarang = sekarang["next"]
  sekarang["next"] = node_baru


def tampilkan_riwayat(riwayat):
  """Menampilkan seluruh catatan riwayat perjalanan di rumah kosong"""
  print("\n=== JURNAL RIWAYAT DI RUMAH KOSONG ===")
  if riwayat["head"] is None:
    print("Belum ada catatan aktivitas.")
    return

  sekarang = riwayat["head"]
  nomor = 1
  while sekarang is not None:
    print(f"{nomor}. {sekarang['catatan']}")
    sekarang = sekarang["next"]
    nomor += 1
  print("=====================================\n")
