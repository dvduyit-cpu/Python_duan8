import argparse
import math

def tinh_dien_tich(dai, rong):
    if not all(math.isfinite(x) and x > 0 for x in (dai, rong)):
        raise ValueError("Kích thước phải dương và hữu hạn")
    return dai * rong

def main():
    p = argparse.ArgumentParser(description="Tính diện tích")
    p.add_argument("dai", type=float)
    p.add_argument("rong", type=float)
    p.add_argument("--donvi", default="m")
    a = p.parse_args()
    try:
        print(f"{tinh_dien_tich(a.dai, a.rong):g} {a.donvi}²")
    except ValueError as loi:
        p.error(str(loi))

if __name__ == "__main__":
    main()
