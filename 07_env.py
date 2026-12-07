import os
from dotenv import load_dotenv

load_dotenv()  # mặc định không ghi đè biến môi trường đã có
muc = float(os.getenv("CH8_MUC_DAT", "5"))
print(f"Mức đạt: {muc}")
