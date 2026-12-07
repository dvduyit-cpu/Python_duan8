from .nghiepvu import tinh_hoc_phi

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
