import unittest
from quanly.nghiepvu import tinh_trung_binh

class TestTrungBinh(unittest.TestCase):
    def test_binh_thuong(self):
        self.assertAlmostEqual(tinh_trung_binh([7, 8, 9]), 8)

    def test_bien(self):
        self.assertEqual(tinh_trung_binh([0, 10]), 5)

    def test_rong(self):
        with self.assertRaises(ValueError):
            tinh_trung_binh([])

    def test_diem_sai(self):
        with self.assertRaises(ValueError):
            tinh_trung_binh([12])

if __name__ == "__main__":
    unittest.main()
