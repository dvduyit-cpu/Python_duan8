import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import tinh_tong

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        self.assertEqual(tinh_tong(3, 5), 8)

    def test_02(self):
        self.assertEqual(tinh_tong(-4, 4), 0)

    def test_03(self):
        self.assertAlmostEqual(tinh_tong(1.2, 2.3), 3.5)

if __name__ == "__main__":
    unittest.main(verbosity=2)
