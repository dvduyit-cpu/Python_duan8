import argparse
from configparser import ConfigParser

p = argparse.ArgumentParser()
p.add_argument("--muc", type=float)
p.add_argument("diem", nargs="+", type=float)
a = p.parse_args()
c = ConfigParser()
c.read("config.ini", encoding="utf-8")
try:
    muc = a.muc if a.muc is not None else c.getfloat("app", "muc_dat", fallback=5)
    if not 0 <= muc <= 10:
        raise ValueError("Mức đạt phải từ 0 đến 10")
except ValueError as loi:
    p.error(str(loi))
print(" ".join(f"{d:g}" for d in a.diem if d >= muc))
