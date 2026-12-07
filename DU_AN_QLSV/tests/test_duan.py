import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from qlsv import nghiepvu, luutru

class TestDuAn(unittest.TestCase):
    def test_thong_ke(self):
        self.assertEqual(nghiepvu.thong_ke([{"diem": 8}], 5), (1, 8, 1))
    def test_rong(self):
        self.assertEqual(nghiepvu.thong_ke([], 5), (0, 0, 0))
    def test_diem_sai(self):
        with self.assertRaises(ValueError):
            nghiepvu.kiem_tra({"ma":"SV01", "ho_ten":"An", "diem":11}, [])
    def test_trung(self):
        with self.assertRaises(ValueError):
            nghiepvu.kiem_tra({"ma":"SV01", "ho_ten":"An", "diem":8}, [{"ma":"SV01"}])
    def test_luu_doc(self):
        with TemporaryDirectory() as thu_muc:
            tep = Path(thu_muc) / "dulieu.csv"
            self.assertEqual(luutru.doc(tep), [])
            luutru.them(tep, {"ma":"SV01", "ho_ten":"An", "diem":8})
            self.assertEqual(luutru.doc(tep)[0]["ma"], "SV01")
