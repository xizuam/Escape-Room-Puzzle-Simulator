
from collections import deque


def buat_queue():
    # Membuat antrean event kosong
    return {"events": deque()}


# Menambahkan event ke antrean
def enqueue(antrean, event):
    antrean["events"].append(event)


# Mengambil event paling depan
def dequeue(antrean):
    if is_empty(antrean):
        return None
    return antrean["events"].popleft()


# Memeriksa apakah queue kosong
def is_empty(antrean):
    return len(antrean["events"]) == 0


# Menampilkan seluruh event
def display(antrean, judul="EVENT QUEUE"):
    if is_empty(antrean):
        print("Queue masih kosong!")
    else:
        print(f"\n===== {judul} =====")

        for i, event in enumerate(antrean["events"], 1):
            print(f"{i}. {event}")

        print("=" * (len(judul) + 12))
