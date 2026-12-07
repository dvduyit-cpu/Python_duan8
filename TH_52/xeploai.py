def xep_loai(diem):
    if not 0 <= diem <= 10:
        raise ValueError("Điểm sai")
    return "Đạt" if diem >= 5 else "Chưa đạt"
