# Bài gộp hồi quy "Công suất bơm và lưu lượng nước". Đáp án và phương án sai (tính từ đúng lỗi) do hq_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hq_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('b0', (), ['b0', 'b0_dau', 'b0_goc', 'b0_nguoc', 'b1c', 'xtb', 'ytb']),
        ('du', (), ['du', 'yh0', 'b0c', 'b1c', 'du_dau', 'du_tb', 'du_chan', 'du_dd']),
        ('psx', (), ['ps', 'ps_bu', 'ps_var', 'ps_tb', 'm1', 'zz', 'phz', 'sig']),
    ])
