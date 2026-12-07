import argparse

def tinh_cong(a):
    print(a.x + a.y)

def tinh_nhan(a):
    print(a.x * a.y)

p = argparse.ArgumentParser(description="Máy tính CLI")
# dest lưu tên lệnh; required bắt buộc chọn lệnh con
lenh = p.add_subparsers(dest="lenh", required=True)
for ten, ham in [("cong", tinh_cong), ("nhan", tinh_nhan)]:
    con = lenh.add_parser(ten, help=f"Phép {ten}")
    con.add_argument("x", type=float)
    con.add_argument("y", type=float)
    # Gắn hàm xử lý tương ứng cho lệnh con
    con.set_defaults(xu_ly=ham)
a = p.parse_args()
a.xu_ly(a)
