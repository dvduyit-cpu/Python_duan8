import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from chiphi import nghiepvu, luutru

class TestDuAn(unittest.TestCase):
    def test_tong(self):
        self.assertEqual(nghiepvu.tong_tien([{"so_tien": 120000}]), 120000)
    def test_rong(self):
        self.assertEqual(nghiepvu.tong_tien([]), 0)
    def test_tien_sai(self):
        with self.assertRaises(ValueError):
            nghiepvu.kiem_tra({"noi_dung":"Giấy", "so_tien":0}, [])
    def test_luu_doc(self):
        with TemporaryDirectory() as thu_muc:
            tep = Path(thu_muc) / "dulieu.csv"
            self.assertEqual(luutru.doc(tep), [])
            luutru.them(tep, {"noi_dung":"Giấy", "so_tien":120000})
            self.assertEqual(luutru.doc(tep)[0]["noi_dung"], "Giấy")
