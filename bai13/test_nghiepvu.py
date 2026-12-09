import unittest
import tempfile
from pathlib import Path
import json, csv, logging, argparse, contextlib, io
from nghiepvu import la_so_chan

class TestBai(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def test_01(self):
        self.assertIs(la_so_chan(8), True)

    def test_02(self):
        self.assertIs(la_so_chan(-3), False)

    def test_03(self):
        self.assertIs(la_so_chan(0), True)

if __name__ == "__main__":
    unittest.main(verbosity=2)
