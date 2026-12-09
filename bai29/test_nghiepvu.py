import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import tao_parser

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        a=tao_parser().parse_args(["them","An","--diem","8.5"]); self.assertEqual((a.lenh,a.ten,a.diem),("them","An",8.5))

    def test_02(self):
        a=tao_parser().parse_args(["danhsach","--dat"]); self.assertIs(a.dat,True); self.assertEqual(a.lenh,"danhsach")

    def test_03(self):
        self.assertIs(tao_parser().parse_args(["danhsach"]).dat,False)

    def test_04(self):
        with self.assertRaises(SystemExit) as cm: tao_parser().parse_args([])
        self.assertEqual(cm.exception.code,2)

if __name__ == "__main__":
    unittest.main(verbosity=2)
