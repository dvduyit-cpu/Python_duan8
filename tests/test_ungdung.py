import subprocess
import sys

def test_file_tam(tmp_path):
    # tmp_path là thư mục riêng do pytest cấp
    tep = tmp_path / "diem.txt"
    tep.write_text("8\n9\n", encoding="utf-8")
    assert tep.read_text(encoding="utf-8").splitlines() == ["8", "9"]

def test_cli():
    kq = subprocess.run([sys.executable, "-m", "quanly", "7", "9"],
                        capture_output=True, text=True, encoding="utf-8",
                        env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"},
                        timeout=5)
    assert kq.returncode == 0
    assert "8.00" in kq.stdout
