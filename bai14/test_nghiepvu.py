import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import chuan_hoa

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        self.assertEqual(chuan_hoa("  nguyễn   văn an  "), "Nguyễn Văn An")

    def test_02(self):
        self.assertEqual(chuan_hoa("TRẦN BÌNH"), "Trần Bình")

    def test_03(self):
        self.assertEqual(chuan_hoa("   "), "")

if __name__ == "__main__":
    unittest.main(verbosity=2)
