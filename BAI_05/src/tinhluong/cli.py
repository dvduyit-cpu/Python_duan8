import argparse
from .nghiepvu import tinh_luong

def main():
    p = argparse.ArgumentParser()
    p.add_argument("gio", type=float)
    p.add_argument("don_gia", type=float)
    a = p.parse_args()
    try:
        print(f"{tinh_luong(a.gio, a.don_gia):.0f} đồng")
    except ValueError as loi:
        p.error(str(loi))
