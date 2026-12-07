import pytest
from xeploai import xep_loai

@pytest.mark.parametrize("diem, mong_doi", [(0, "Chưa đạt"), (4.99, "Chưa đạt"), (5, "Đạt"), (10, "Đạt")])
def test_xep_loai(diem, mong_doi):
    assert xep_loai(diem) == mong_doi

def test_diem_sai():
    with pytest.raises(ValueError):
        xep_loai(11)
