import math

def tinh_hoc_phi(so_tiet, don_gia, giam=0):
    # Kiểm tra dữ liệu trước khi tính tiền
    if so_tiet <= 0 or not math.isfinite(don_gia) or don_gia < 0 or not 0 <= giam <= 100:
        raise ValueError("Dữ liệu không hợp lệ")
    return so_tiet * don_gia * (1 - giam / 100)
