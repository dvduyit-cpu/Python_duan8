import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import kiem_tra_diem

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        logger=logging.getLogger("bai27.valid");
        with self.assertLogs(logger,level="INFO") as cm: self.assertIs(kiem_tra_diem(8,logger),True)
        self.assertIn("INFO",cm.output[0]); self.assertIn("Điểm hợp lệ",cm.output[0])

    def test_02(self):
        logger=logging.getLogger("bai27.invalid");
        with self.assertLogs(logger,level="ERROR") as cm: self.assertIs(kiem_tra_diem(11,logger),False)
        self.assertIn("Điểm không hợp lệ",cm.output[0])

    def test_03(self):
        logger=logging.getLogger("bai27.boundary");
        with self.assertLogs(logger,level="INFO"): self.assertIs(kiem_tra_diem(0,logger),True); self.assertIs(kiem_tra_diem(10,logger),True)

if __name__ == "__main__":
    unittest.main(verbosity=2)
