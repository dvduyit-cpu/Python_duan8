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
        p=tao_parser(); self.assertIsInstance(p,argparse.ArgumentParser); a=p.parse_args(["3","--don-gia","20.5"]); self.assertEqual((a.so_luong,a.don_gia,a.giam),(3,20.5,0))

    def test_02(self):
        a=tao_parser().parse_args(["2","--don-gia","10","--giam","15"]); self.assertEqual(a.giam,15.0)

    def test_03(self):
        with self.assertRaises(SystemExit) as cm: tao_parser().parse_args(["abc","--don-gia","10"])
        self.assertEqual(cm.exception.code,2)

    def test_04(self):
        with self.assertRaises(SystemExit) as cm: tao_parser().parse_args(["2"])
        self.assertEqual(cm.exception.code,2)

if __name__ == "__main__":
    unittest.main(verbosity=2)
