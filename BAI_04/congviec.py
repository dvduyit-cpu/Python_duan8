import argparse
from pathlib import Path

TEP = Path("congviec.txt")

def them(ten):
    if not ten.strip():
        raise ValueError("Công việc rỗng")
    with TEP.open("a", encoding="utf-8") as f:
        f.write(ten.strip() + "\n")

def xem():
    if not TEP.exists():
        print("Chưa có công việc")
        return
    for i, dong in enumerate(TEP.read_text(encoding="utf-8").splitlines(), 1):
        print(f"{i}. {dong}")

p = argparse.ArgumentParser()
s = p.add_subparsers(dest="lenh", required=True)
t = s.add_parser("them")
t.add_argument("ten")
s.add_parser("xem")
a = p.parse_args()
try:
    if a.lenh == "them":
        them(a.ten)
    else:
        xem()
except ValueError as loi:
    p.error(str(loi))
