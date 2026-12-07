Mở thư mục này bằng VS Code.
Tạo test riêng, mỗi phương thức test kiểm tra một trường hợp. Đọc OK hoặc FAIL ở cuối.

python -m pip install -e .
python -m unittest discover -s tests -p test_hocphi.py -v

Kết quả dự kiến:
Ran 4 tests ...
OK
