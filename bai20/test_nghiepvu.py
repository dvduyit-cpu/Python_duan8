import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import SinhVien

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        s = SinhVien("SV01", "An", 7); self.assertEqual((s.ma, s.ten, s.diem), ("SV01", "An", 7))

    def test_02(self):
        self.assertIs(SinhVien("SV02", "Bình", 5).dat(), True)

    def test_03(self):
        self.assertIs(SinhVien("SV03", "Cường", 6).dat(7), False)

    def test_04(self):
        with self.assertRaises(ValueError): SinhVien("SV04", "Duy", 12)

if __name__ == "__main__":
    unittest.main(verbosity=2)
