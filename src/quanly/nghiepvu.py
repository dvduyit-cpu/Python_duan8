import math

def tinh_trung_binh(danh_sach):
    """Trả về trung bình của danh sách điểm hợp lệ."""
    if not danh_sach:
        raise ValueError("Danh sách rỗng")
    if any(not math.isfinite(d) or not 0 <= d <= 10 for d in danh_sach):
        raise ValueError("Điểm phải từ 0 đến 10")
    return sum(danh_sach) / len(danh_sach)
