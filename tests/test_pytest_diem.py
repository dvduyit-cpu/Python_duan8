import pytest
from quanly.nghiepvu import tinh_trung_binh

@pytest.mark.parametrize("diem, mong_doi", [
    ([7, 8, 9], 8),
    ([0, 10], 5),
    ([8], 8),
])
def test_trung_binh(diem, mong_doi):
    assert tinh_trung_binh(diem) == pytest.approx(mong_doi)

def test_rong():
    with pytest.raises(ValueError):
        tinh_trung_binh([])

def test_diem_sai():
    with pytest.raises(ValueError):
        tinh_trung_binh([11])
