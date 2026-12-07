import unittest
from hocphi.nghiepvu import tinh_hoc_phi

class TestHocPhi(unittest.TestCase):
    def test_giam_20(self):
        self.assertAlmostEqual(tinh_hoc_phi(10, 50000, 20), 400000)
    def test_khong_giam(self):
        self.assertEqual(tinh_hoc_phi(10, 50000), 500000)
    def test_giam_het(self):
        self.assertEqual(tinh_hoc_phi(10, 50000, 100), 0)
    def test_so_tiet_am(self):
        with self.assertRaises(ValueError):
            tinh_hoc_phi(-1, 50000)
