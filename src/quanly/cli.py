import argparse
from .nghiepvu import tinh_trung_binh  # import tương đối

def main():
    p = argparse.ArgumentParser(description="Quản lý điểm")
    p.add_argument("diem", nargs="+", type=float)
    a = p.parse_args()
    try:
        print(f"Trung bình: {tinh_trung_binh(a.diem):.2f}")
    except ValueError as loi:
        p.error(str(loi))
