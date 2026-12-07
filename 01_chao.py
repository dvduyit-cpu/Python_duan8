import argparse
# Tạo bộ phân tích lệnh và mô tả chương trình
bo_doc = argparse.ArgumentParser(description="Chào sinh viên")
# ho_ten là đối số bắt buộc theo vị trí
bo_doc.add_argument("ho_ten", help="Họ và tên sinh viên")
# Đọc đối số từ Terminal
tham_so = bo_doc.parse_args()
print(f"Xin chào {tham_so.ho_ten}!")
