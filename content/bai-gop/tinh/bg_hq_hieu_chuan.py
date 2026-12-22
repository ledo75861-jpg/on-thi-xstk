# Bài gộp hồi quy "Hiệu chuẩn một thiết bị đo nồng độ". Đáp án và phương án sai (tính từ đúng lỗi) do hq_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hq_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('sig', (), ['sigd', 'sigd_n1', 'sigd_var', 'sigd_sst', 'sse', 'nu']),
        ('ktc1', (), ['k1', 'k1_1p', 'k1_sxx', 'k1_var', 'b1c', 'se1', 't', 'e1', 'nu']),
        ('du', (), ['du', 'yh0', 'b0c', 'b1c', 'du_dau', 'du_tb', 'du_chan']),
        ('t0kl', (), ['tk', 'tk_nguoc', 'tk_se1', 'tk_tb2', 'tk_n', 'tq', 't', 'dau', 'ketluan', 'nu']),
    ])
