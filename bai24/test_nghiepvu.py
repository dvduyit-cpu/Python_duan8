import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import luu_json, doc_json

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        p=self.folder/"a.json"; d={"ten":"Cà Mau","diem":[8,9]}; luu_json(p,d); self.assertEqual(doc_json(p),d); self.assertIn("Cà Mau",p.read_text(encoding="utf-8"))

    def test_02(self):
        p=self.folder/"b.json"; luu_json(p,[]); self.assertEqual(doc_json(p),[])

    def test_03(self):
        p=self.folder/"bad.json"; p.write_text("{",encoding="utf-8");
        with self.assertRaises(json.JSONDecodeError): doc_json(p)

if __name__ == "__main__":
    unittest.main(verbosity=2)
