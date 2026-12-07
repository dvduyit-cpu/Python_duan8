import logging
from pathlib import Path

Path("logs").mkdir(exist_ok=True)
logging.basicConfig(filename="logs/ungdung.log", encoding="utf-8",
                    level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(name)s %(message)s")
logger = logging.getLogger(__name__)
logger.debug("Chi tiết kiểm thử")
logger.info("Bắt đầu chương trình")
logger.warning("Dữ liệu mẫu chưa đầy đủ")
try:
    ket_qua = 10 / 0
except ZeroDivisionError:
    logger.exception("Không thể chia cho 0")
print("Đã ghi log")
