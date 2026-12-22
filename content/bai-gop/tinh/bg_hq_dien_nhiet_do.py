# Bài gộp hồi quy "Nhiệt độ ngoài trời và điện năng tiêu thụ". Đáp án và phương án sai (tính từ đúng lỗi) do hq_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hq_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('r2', (), ['r2_d', 'r2_d_r', 'r2_d_bu', 'r2_d_tl']),
        ('sig', (), ['sigd', 'sigd_n1', 'sigd_var', 'sigd_sst', 'sse', 'nu']),
        ('ktc1', (), ['k1', 'k1_1p', 'k1_sxx', 'k1_var', 'b1c', 'se1', 't', 'e1', 'nu']),
        ('du', (), ['du', 'yh0', 'b0c', 'b1c', 'du_dau', 'du_tb', 'du_chan']),
    ])
