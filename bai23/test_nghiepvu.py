import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import doc_diem

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        p=self.folder/"d.csv"; p.write_text("ma,diem\nSV01,8.5\nSV02,6\n",encoding="utf-8-sig"); self.assertEqual(doc_diem(p), {"SV01":8.5,"SV02":6.0})

    def test_02(self):
        p=self.folder/"d.csv"; p.write_text("ma,diem\n",encoding="utf-8"); self.assertEqual(doc_diem(p), {})

    def test_03(self):
        p=self.folder/"d.csv"; p.write_text("ma,diem\nSV01,abc\n",encoding="utf-8");
        with self.assertRaises(ValueError): doc_diem(p)

if __name__ == "__main__":
    unittest.main(verbosity=2)
