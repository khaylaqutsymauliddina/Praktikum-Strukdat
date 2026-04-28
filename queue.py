import time
from collections import deque

def show(q):
    print("Queue:", list(q))
    time.sleep(1)

# =========================
# 1. PRINTER QUEUE
# =========================
def printer():
    q = deque(["A.pdf", "B.doc", "C.jpg"])
    while q:
        show(q)
        print("Cetak:", q.popleft())
        time.sleep(1)

# =========================
# 2. HOT POTATO
# =========================
def hot_potato():
    q = deque(["A", "B", "C", "D"])
    while len(q) > 1:
        q.append(q.popleft())
        show(q)
        print("Keluar:", q.popleft())
    print("Pemenang:", q[0])

# =========================
# 3. PRIORITY QUEUE (RS)
# =========================
def hospital():
    data = [("Khayla",0), ("Airin",2), ("Vita",1)]
    data.sort(key=lambda x: x[1])
    for d in data:
        print("Dipanggil:", d[0])
        time.sleep(1)

# =========================
# 4. BFS
# =========================
def bfs():
    g = {'A':['B','C'], 'B':[], 'C':[]}
    q = deque(['A'])
    visited = []

    while q:
        show(q)
        n = q.popleft()
        print("Kunjungi:", n)
        visited.append(n)
        for x in g[n]:
            if x not in visited:
                q.append(x)

# =========================
# 5. SIMULASI LOKET
# =========================
def loket():
    q = deque(["P1","P2","P3"])
    while q:
        show(q)
        print("Layani:", q.popleft())
        time.sleep(1)

# =========================
# MENU
# =========================
while True:
    print("\n1.Printer 2.HotPotato 3.RS 4.BFS 5.Loket 0.Keluar")
    p = input("Pilih: ")

    if p=="1": printer()
    elif p=="2": hot_potato()
    elif p=="3": hospital()
    elif p=="4": bfs()
    elif p=="5": loket()
    elif p=="0": break