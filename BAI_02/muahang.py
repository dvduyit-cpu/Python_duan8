import math

def tinh_tien(so_luong, don_gia, giam=0):
    # Kiểm tra dữ liệu trước khi tính tiền
    if so_luong <= 0 or not math.isfinite(don_gia) or don_gia < 0 or not 0 <= giam <= 100:
        raise ValueError("Dữ liệu không hợp lệ")
    return so_luong * don_gia * (1 - giam / 100)

import argparse

def main():
    parser = argparse.ArgumentParser(description="Tính tiền mua hàng")
    parser.add_argument("so_luong", type=int)
    parser.add_argument("don_gia", type=float)
    parser.add_argument("--giam", type=float, default=0)
    args = parser.parse_args()
    try:
        print(f"{tinh_tien(args.so_luong, args.don_gia, args.giam):.0f} đồng")
    except ValueError as loi:
        parser.error(str(loi))

if __name__ == "__main__":
    main()
