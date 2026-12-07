import unittest
from dientich import tinh_dien_tich

class TestDienTich(unittest.TestCase):
    def test_binh_thuong(self):
        self.assertEqual(tinh_dien_tich(5, 7), 35)
    def test_mot(self):
        self.assertEqual(tinh_dien_tich(1, 1), 1)
    def test_am(self):
        with self.assertRaises(ValueError):
            tinh_dien_tich(-1, 5)
    def test_khong(self):
        with self.assertRaises(ValueError):
            tinh_dien_tich(5, 0)
