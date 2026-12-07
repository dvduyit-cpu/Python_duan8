Mở thư mục này bằng VS Code.
Tạo package giống dự án quản lý sinh viên nhưng đổi dữ liệu thành nội dung và số tiền. Kết quả cuối là ứng dụng CLI lưu CSV, đọc INI, ghi log và có kiểm thử.

python -m pip install -e .
python -m chiphi them "Văn phòng phẩm" 120000
python -m chiphi danhsach
python -m chiphi tong
python -m unittest discover -s tests -v

Kết quả dự kiến:
Đã lưu dữ liệu
Văn phòng phẩm | 120000 đồng
Tổng chi: 120000 đồng
Ran 4 tests ... OK
