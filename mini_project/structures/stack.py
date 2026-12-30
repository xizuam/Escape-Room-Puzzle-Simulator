# Anggota 2 - Stack (Navigasi Kembali)


def buat_stack():
  """Stack (LIFO) untuk menyimpan jejak ruangan agar pemain bisa kembali"""
  return []


def push_ruangan(stack, nama_ruangan):
  """Menyimpan ruangan saat ini ke Stack sebelum berpindah ke ruangan lain"""
  stack.append(nama_ruangan)


def pop_ruangan(stack):
  """Mengambil dan menghapus ruangan terakhir untuk kembali ke ruangan sebelumnya"""
  if is_empty(stack):
    return None
  return stack.pop()


def is_empty(stack):
  """Mengecek apakah tumpukan jejak ruangan masih kosong"""
  return len(stack) == 0
