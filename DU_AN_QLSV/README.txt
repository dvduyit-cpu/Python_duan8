Mở thư mục này bằng VS Code.
Tạo lần lượt module nghiệp vụ, lưu trữ, cấu hình, CLI và điểm vào __main__.py. Tạo file cấu hình, cài package, chạy lệnh thêm trước lệnh thống kê. Dữ liệu lưu ở data/dulieu.csv, nhật ký ở logs/app.log. Thử thêm lại SV01 để kiểm tra lỗi trùng mã.

python -m pip install -e .
python -m qlsv --help
python -m qlsv them SV01 "Nguyễn Văn An" 8
python -m qlsv danhsach
python -m qlsv thongke
python -m unittest discover -s tests -v

Kết quả dự kiến:
Đã lưu dữ liệu
SV01 | Nguyễn Văn An | 8.00
Số sinh viên: 1
Điểm trung bình: 8.00
Số đạt: 1
Ran 5 tests ... OK
