import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import main

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        p=self.folder/"sv.csv"; self.assertEqual(main(["them","SV01","An","8","--file",str(p)]),0); self.assertEqual(main(["them","SV02","Bình","6","--file",str(p)]),0);
        with p.open(encoding="utf-8",newline="") as f: rows=list(csv.DictReader(f))
        self.assertEqual([r["ma"] for r in rows],["SV01","SV02"]); self.assertEqual([float(r["diem"]) for r in rows],[8,6])
        with contextlib.redirect_stdout(io.StringIO()) as out: self.assertEqual(main(["thongke","--file",str(p)]),0)
        self.assertEqual(out.getvalue().strip(),"Số sinh viên: 2\nĐiểm trung bình: 7.00")

    def test_02(self):
        p=self.folder/"sv.csv"; self.assertEqual(main(["them","SV01","An","11","--file",str(p)]),1); self.assertFalse(p.exists())

    def test_03(self):
        p=self.folder/"sv.csv"; main(["them","SV01","An","8","--file",str(p)]); before=p.read_bytes(); self.assertEqual(main(["them","SV01","Khác","9","--file",str(p)]),1); self.assertEqual(p.read_bytes(),before)

    def test_04(self):
        p=self.folder/"sv.csv";
        with contextlib.redirect_stdout(io.StringIO()) as out: self.assertEqual(main(["thongke","--file",str(p)]),0)
        self.assertEqual(out.getvalue().strip(),"Số sinh viên: 0\nĐiểm trung bình: 0.00")

if __name__ == "__main__":
    unittest.main(verbosity=2)
