import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import xep_loai

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        self.assertEqual(xep_loai(8), "Giỏi")

    def test_02(self):
        self.assertEqual(xep_loai(6.5), "Khá")

    def test_03(self):
        self.assertEqual(xep_loai(5), "Trung bình")

    def test_04(self):
        self.assertEqual(xep_loai(4.99), "Chưa đạt")

    def test_05(self):
        with self.assertRaises(ValueError): xep_loai(11)

if __name__ == "__main__":
    unittest.main(verbosity=2)
