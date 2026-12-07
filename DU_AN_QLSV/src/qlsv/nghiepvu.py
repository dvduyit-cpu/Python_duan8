import math

def kiem_tra(du_lieu, danh_sach):
    if not du_lieu["ma"].strip() or not du_lieu["ho_ten"].strip():
        raise ValueError("Mã và họ tên không được rỗng")
    if not 0 <= du_lieu["diem"] <= 10:
        raise ValueError("Điểm phải từ 0 đến 10")
    if any(sv["ma"] == du_lieu["ma"] for sv in danh_sach):
        raise ValueError("Mã sinh viên đã tồn tại")

def thong_ke(danh_sach, muc):
    diem = [float(sv["diem"]) for sv in danh_sach]
    return len(diem), sum(diem)/len(diem) if diem else 0, sum(d >= muc for d in diem)
