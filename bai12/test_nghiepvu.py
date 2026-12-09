import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import dien_tich

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        self.assertEqual(dien_tich(5, 3), 15)

    def test_02(self):
        self.assertAlmostEqual(dien_tich(2.5, 4), 10)

    def test_03(self):
        with self.assertRaises(ValueError): dien_tich(0, 4)

    def test_04(self):
        with self.assertRaises(ValueError): dien_tich(3, -1)

if __name__ == "__main__":
    unittest.main(verbosity=2)
