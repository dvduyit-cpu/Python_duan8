import argparse
import logging
from pathlib import Path

Path("logs").mkdir(exist_ok=True)
logging.basicConfig(filename="logs/diem.log", level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(message)s", encoding="utf-8")
p = argparse.ArgumentParser()
p.add_argument("diem", type=float)
a = p.parse_args()
if 0 <= a.diem <= 10:
    logging.info("Điểm hợp lệ")
    print("INFO: Điểm hợp lệ")
else:
    logging.error("Điểm không hợp lệ")
    print("ERROR: Điểm không hợp lệ")
