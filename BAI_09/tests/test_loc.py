import pytest
from loc import loc_diem

@pytest.mark.parametrize("ds, kieu, mong_doi", [([3,5,8], "dat", [5,8]), ([3,5,8], "chuadat", [3]), ([], "dat", [])])
def test_loc(ds, kieu, mong_doi):
    ban_dau = ds.copy()
    assert loc_diem(ds, 5, kieu) == mong_doi
    assert ds == ban_dau

def test_sai():
    with pytest.raises(ValueError):
        loc_diem([11])
