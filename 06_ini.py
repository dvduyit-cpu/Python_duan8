from configparser import ConfigParser
from pathlib import Path

tep = Path("config.ini")
if not tep.is_file():
    raise SystemExit("Thiếu config.ini")
c = ConfigParser()
c.read(tep, encoding="utf-8")
print(c.get("app", "ten"))
print(c.getfloat("app", "muc_dat"))
print(c.getboolean("app", "debug"))
