import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import them_viec

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        p = self.folder / "viec.txt"; them_viec(p, "  Học Python  "); them_viec(p, "Ôn bài"); self.assertEqual(p.read_text(encoding="utf-8"), "Học Python\nÔn bài\n")

    def test_02(self):
        p = self.folder / "viec.txt"; p.write_text("Cũ\n", encoding="utf-8"); them_viec(p, "Mới"); self.assertEqual(p.read_text(encoding="utf-8"), "Cũ\nMới\n")

    def test_03(self):
        with self.assertRaises(ValueError): them_viec(self.folder / "x.txt", "  ")

if __name__ == "__main__":
    unittest.main(verbosity=2)
