
from collections import deque


def buat_graph():
    return {
        # Menyimpan semua ruangan
        "graph": {},

        # Menyimpan syarat akses ruangan
        "requirements": {
            "Gudang": ["Kunci"],
            "Garasi": ["Linggis"],
            "Keluar": ["Nota 1", "Nota 2"]
        },

        # Password pintu keluar
        "exit_password": "321123"
    }

# Menambahkan ruangan (Vertex)
def add_vertex(rumah, room):
    if room not in rumah["graph"]:
        rumah["graph"][room] = []

# Menghubungkan dua ruangan (dua arah)
def connect(rumah, room_a, room_b):
    add_vertex(rumah, room_a)
    add_vertex(rumah, room_b)
    rumah["graph"][room_a].append(room_b)
    rumah["graph"][room_b].append(room_a)

# Memeriksa syarat masuk ruangan
def can_enter(rumah, destination, inventory=None, password=None, verbose=True):

    if inventory is None:
        inventory = []

    # Memeriksa item yang dibutuhkan
    required_items = rumah["requirements"].get(destination, [])

    for item in required_items:
        if item not in inventory:
            if verbose:
                print(f"Akses ditolak! Kamu membutuhkan {item}.")
            return False

    # Memeriksa password pintu keluar
    if destination == "Keluar":

        if password != rumah["exit_password"]:
            if verbose:
                print("Password salah! Pintu keluar masih terkunci.")
            return False

    return True

# Mengecek apakah ruangan masih terkunci (syarat item belum terpenuhi)
def is_locked(rumah, room, inventory=None):
    inventory = inventory or []
    required = rumah["requirements"].get(room, [])
    return not all(item in inventory for item in required)

# Berpindah ruangan secara langsung
def move(rumah, current_room, destination, inventory=None):

    if current_room not in rumah["graph"]:
        print("Ruangan asal tidak ditemukan!")
        return current_room

    if destination not in rumah["graph"][current_room]:
        print("Ruangan tujuan tidak ditemukan!")
        return current_room

    # Memeriksa akses ruangan tujuan
    if not can_enter(rumah, destination, inventory):
        return current_room

    print(f"\nBerhasil berpindah!")
    print(f"Dari: {current_room}")
    print(f"Ke: {destination}")

    return destination

# Mencari jalur menggunakan BFS
def bfs(rumah, start, destination, inventory=None):

    if start not in rumah["graph"]:
        print("Ruangan awal tidak ditemukan!")
        return None

    if destination not in rumah["graph"]:
        print("Ruangan tujuan tidak ditemukan!")
        return None

    if start == destination:
        return [start]

    queue = deque([[start]])
    visited = {start}

    while queue:

        path = queue.popleft()
        current = path[-1]

        for neighbor in rumah["graph"][current]:

            if neighbor not in visited:

                # Memeriksa syarat akses
                if not can_enter(rumah,
                    neighbor,
                    inventory,
                    verbose=False
                ):
                    continue

                new_path = path + [neighbor]

                if neighbor == destination:

                    print("\n===== JALUR DITEMUKAN =====")
                    print(" -> ".join(new_path))
                    print("===========================")

                    return new_path

                visited.add(neighbor)
                queue.append(new_path)

    print("\nJalur tidak ditemukan!")
    return None


# ===================================
# MEMBUAT GRAPH ESCAPE ROOM
# ===================================

def buat_graph_escape_room(hubungan):
    """Bangun graph dari daftar pasangan ruangan (denah rumah)."""

    rumah = buat_graph()

    for ruangan_a, ruangan_b in hubungan:
        connect(rumah, ruangan_a, ruangan_b)

    # Pintu keluar berada di Ruang Tamu
    connect(rumah, "Ruang Tamu", "Keluar")

    return rumah
