import argparse

def loc_diem(danh_sach, muc=5, kieu="dat"):
    if not 0 <= muc <= 10 or any(not 0 <= d <= 10 for d in danh_sach):
        raise ValueError("Điểm và mức đạt phải từ 0 đến 10")
    if kieu not in ("dat", "chuadat"):
        raise ValueError("Kiểu lọc sai")
    return [d for d in danh_sach if (d >= muc if kieu == "dat" else d < muc)]

def main():
    p = argparse.ArgumentParser()
    p.add_argument("diem", nargs="+", type=float)
    p.add_argument("--muc", type=float, default=5)
    p.add_argument("--kieu", choices=["dat", "chuadat"], default="dat")
    a = p.parse_args()
    try:
        ket_qua = loc_diem(a.diem, a.muc, a.kieu)
        print(ket_qua)
        print("Số lượng:", len(ket_qua))
    except ValueError as loi:
        p.error(str(loi))

if __name__ == "__main__":
    main()
