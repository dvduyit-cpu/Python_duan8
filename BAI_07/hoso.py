import argparse
import logging
from pathlib import Path

Path("logs").mkdir(exist_ok=True)
logging.basicConfig(filename="logs/hoso.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s", encoding="utf-8")
p = argparse.ArgumentParser()
p.add_argument("ma")
a = p.parse_args()
ma = a.ma.strip()
if ma:
    logging.info("Hồ sơ hợp lệ: %s", ma)
    print("Hồ sơ hợp lệ")
else:
    logging.warning("Mã hồ sơ rỗng")
    print("Mã hồ sơ rỗng")
