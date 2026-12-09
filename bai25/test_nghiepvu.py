import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import thong_ke

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        (self.folder/"a.TXT").touch(); (self.folder/"b.csv").touch(); (self.folder/"x.json").mkdir(); self.assertEqual(thong_ke(self.folder), {"txt":1,"csv":1,"json":0})

    def test_02(self):
        self.assertEqual(thong_ke(self.folder), {"txt":0,"csv":0,"json":0})

    def test_03(self):
        (self.folder/"sub").mkdir(); (self.folder/"sub"/"a.txt").touch(); self.assertEqual(thong_ke(self.folder)["txt"],0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
