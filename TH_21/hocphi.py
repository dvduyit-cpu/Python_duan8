import math

def tinh_hoc_phi(so_tiet, don_gia, giam=0):
    # Kiểm tra dữ liệu trước khi tính tiền
    if so_tiet <= 0 or not math.isfinite(don_gia) or don_gia < 0 or not 0 <= giam <= 100:
        raise ValueError("Dữ liệu không hợp lệ")
    return so_tiet * don_gia * (1 - giam / 100)

import argparse

def main():
    parser = argparse.ArgumentParser(description="Tính học phí")
    parser.add_argument("so_tiet", type=int)
    parser.add_argument("don_gia", type=float)
    parser.add_argument("--giam", type=float, default=0)
    args = parser.parse_args()
    try:
        print(f"{tinh_hoc_phi(args.so_tiet, args.don_gia, args.giam):.0f} đồng")
    except ValueError as loi:
        parser.error(str(loi))

if __name__ == "__main__":
    main()
