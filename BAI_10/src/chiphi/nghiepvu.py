import math

def kiem_tra(du_lieu, danh_sach):
    if not du_lieu["noi_dung"].strip():
        raise ValueError("Nội dung không được rỗng")
    if not math.isfinite(du_lieu["so_tien"]) or du_lieu["so_tien"] <= 0:
        raise ValueError("Số tiền phải dương và hữu hạn")

def tong_tien(danh_sach):
    return sum(float(dong["so_tien"]) for dong in danh_sach)
