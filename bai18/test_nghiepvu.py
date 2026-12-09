import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import tan_suat

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        self.assertEqual(tan_suat(["A", "B", "A"]), {"A": 2, "B": 1})

    def test_02(self):
        self.assertEqual(tan_suat([]), {})

    def test_03(self):
        self.assertEqual(tan_suat([1, 1, 1]), {1: 3})

if __name__ == "__main__":
    unittest.main(verbosity=2)
