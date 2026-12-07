from pathlib import Path
from configparser import ConfigParser

def doc_cau_hinh():
    c = ConfigParser()
    c.read("config.ini", encoding="utf-8")
    tep = Path(c.get("app", "tep", fallback="data/dulieu.csv"))
    muc = c.getfloat("app", "muc_dat", fallback=5)
    if not 0 <= muc <= 10:
        raise ValueError("Mức đạt sai")
    return tep, muc
