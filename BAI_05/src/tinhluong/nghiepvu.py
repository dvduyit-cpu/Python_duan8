import math

def tinh_luong(gio, don_gia):
    if not all(math.isfinite(x) and x >= 0 for x in (gio, don_gia)):
        raise ValueError("Dữ liệu sai")
    return gio * don_gia
