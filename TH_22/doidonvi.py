import argparse
import math

parser = argparse.ArgumentParser(description="Đổi đơn vị")
lenh = parser.add_subparsers(dest="lenh", required=True)
for ten in ("km-m", "m-km"):
    con = lenh.add_parser(ten)
    con.add_argument("so", type=float)
a = parser.parse_args()
if not math.isfinite(a.so) or a.so < 0:
    parser.error("Số phải hữu hạn và không âm")
if a.lenh == "km-m":
    print(f"{a.so * 1000:g} m")
else:
    print(f"{a.so / 1000:g} km")
