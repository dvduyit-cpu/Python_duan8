import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import tinh_tien

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        self.assertEqual(tinh_tien(3, 100), 300)

    def test_02(self):
        self.assertAlmostEqual(tinh_tien(2, 100, 15), 170)

    def test_03(self):
        with self.assertRaises(ValueError): tinh_tien(1, 100, 110)

    def test_04(self):
        with self.assertRaises(ValueError): tinh_tien(-1, 100)

if __name__ == "__main__":
    unittest.main(verbosity=2)
