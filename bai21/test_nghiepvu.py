import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import dem_dong

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        p = self.folder / "a.txt"; p.write_text("An\n\nBình\n", encoding="utf-8"); self.assertEqual(dem_dong(p), 3)

    def test_02(self):
        p = self.folder / "empty.txt"; p.touch(); self.assertEqual(dem_dong(p), 0)

    def test_03(self):
        with self.assertRaises(FileNotFoundError): dem_dong(self.folder / "missing.txt")

if __name__ == "__main__":
    unittest.main(verbosity=2)
