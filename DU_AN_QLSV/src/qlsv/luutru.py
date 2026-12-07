import csv

COT = ['ma', 'ho_ten', 'diem']

def doc(tep):
    if not tep.exists():
        return []
    with tep.open("r", newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def them(tep, du_lieu):
    tep.parent.mkdir(parents=True, exist_ok=True)
    can_tieu_de = not tep.exists() or tep.stat().st_size == 0
    with tep.open("a", newline="", encoding="utf-8-sig") as f:
        ghi = csv.DictWriter(f, fieldnames=COT)
        if can_tieu_de:
            ghi.writeheader()
        ghi.writerow(du_lieu)
