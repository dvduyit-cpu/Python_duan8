import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import doc_muc_dat

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        p=self.folder/"a.ini"; p.write_text("[thi]\nmuc_dat=6.5\n",encoding="utf-8"); self.assertEqual(doc_muc_dat(p),6.5)

    def test_02(self):
        self.assertEqual(doc_muc_dat(self.folder/"missing.ini"),5.0)

    def test_03(self):
        p=self.folder/"a.ini"; p.write_text("[thi]\nmuc_dat=abc\n",encoding="utf-8");
        with self.assertRaises(ValueError): doc_muc_dat(p)

if __name__ == "__main__":
    unittest.main(verbosity=2)
