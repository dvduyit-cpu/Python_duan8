import argparse
import logging
from pathlib import Path
from . import nghiepvu, luutru
from .cauhinh import doc_cau_hinh

def main():
    # Khai báo các lệnh trước khi thực thi nghiệp vụ
    p = argparse.ArgumentParser(description="Quản lý dữ liệu")
    lenh = p.add_subparsers(dest="lenh", required=True)
    t = lenh.add_parser("them", help="Thêm bản ghi")
    t.add_argument("ma")
    t.add_argument("ho_ten")
    t.add_argument("diem", type=float)
    lenh.add_parser("thongke")
    lenh.add_parser("danhsach")
    a = p.parse_args()
    Path("logs").mkdir(exist_ok=True)
    logging.basicConfig(filename="logs/app.log", level=logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s", encoding="utf-8")
    try:
        tep, muc = doc_cau_hinh()
        danh_sach = luutru.doc(tep)
        if a.lenh == "them":
            du_lieu = {"ma": a.ma.strip(), "ho_ten": a.ho_ten.strip(), "diem": a.diem}
            nghiepvu.kiem_tra(du_lieu, danh_sach)
            luutru.them(tep, du_lieu)
            logging.info("Thêm bản ghi thành công")
            print("Đã lưu dữ liệu")
        elif a.lenh == "danhsach":
            if not danh_sach:
                print("Chưa có dữ liệu")
            for dong in danh_sach:
                print(f"{dong['ma']} | {dong['ho_ten']} | {float(dong['diem']):.2f}")
        else:
            n, tb, dat = nghiepvu.thong_ke(danh_sach, muc)
            print(f"Số sinh viên: {n}\nĐiểm trung bình: {tb:.2f}\nSố đạt: {dat}")
    except (ValueError, OSError) as loi:
        logging.error("Xử lý thất bại: %s", loi)
        p.exit(1, f"Lỗi: {loi}\n")
