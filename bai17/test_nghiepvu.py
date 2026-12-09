import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import loc_diem

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        self.assertEqual(loc_diem([3, 5, 8, 4]), [5, 8])

    def test_02(self):
        self.assertEqual(loc_diem([5, 7, 9], 7), [7, 9])

    def test_03(self):
        self.assertEqual(loc_diem([]), [])

if __name__ == "__main__":
    unittest.main(verbosity=2)
