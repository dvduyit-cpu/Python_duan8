import argparse
p = argparse.ArgumentParser(description="Lọc danh sách điểm")
p.add_argument("diem", nargs="+", type=float,
               help="Một hoặc nhiều điểm")
p.add_argument("-m", "--muc", type=float, default=5)
p.add_argument("--kieu", choices=["dat", "chuadat"], default="dat")
p.add_argument("-v", "--verbose", action="store_true")
a = p.parse_args()
if not all(0 <= d <= 10 for d in a.diem) or not 0 <= a.muc <= 10:
    p.error("Điểm và mức phải từ 0 đến 10")
ket_qua = [d for d in a.diem if (d >= a.muc) == (a.kieu == "dat")]
if a.verbose:
    print(f"Mức lọc: {a.muc}; loại: {a.kieu}")
print(ket_qua)
