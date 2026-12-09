import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import trung_binh

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        self.assertAlmostEqual(trung_binh([4, 7, 9]), 20/3)

    def test_02(self):
        self.assertEqual(trung_binh([8]), 8)

    def test_03(self):
        with self.assertRaises(ValueError): trung_binh([])

if __name__ == "__main__":
    unittest.main(verbosity=2)
