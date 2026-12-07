import argparse
bo_doc = argparse.ArgumentParser(description="Tính điểm tổng kết")
bo_doc.add_argument("--giuaky", type=float, required=True)
bo_doc.add_argument("--cuoiky", type=float, required=True)
bo_doc.add_argument("--tyle", type=float, default=0.4,
                    help="Tỷ trọng giữa kỳ, mặc định 0.4")
a = bo_doc.parse_args()
# Kiểm tra điều kiện nghiệp vụ sau khi chuyển kiểu
if not (0 <= a.giuaky <= 10 and 0 <= a.cuoiky <= 10):
    bo_doc.error("Điểm phải từ 0 đến 10")
if not 0 <= a.tyle <= 1:
    bo_doc.error("Tỷ trọng phải từ 0 đến 1")
print(f"Tổng kết: {a.giuaky*a.tyle + a.cuoiky*(1-a.tyle):.2f}")
