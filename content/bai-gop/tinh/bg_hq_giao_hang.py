# Bài gộp hồi quy "Khoảng cách và thời gian giao hàng". Đáp án và phương án sai (tính từ đúng lỗi) do hq_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hq_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('b1', (), ['b1', 'b1_xy', 'b1_goc', 'b1_r', 'sxx', 'sxy_c']),
        ('sse', (), ['sse_d', 'syy', 'ssr', 'sse_d_sst', 'sse_d_ssr', 'sse_d_mse', 'sse_d_b1']),
        ('t1kl', (), ['tk', 'tk_nguoc', 'tk_sxx', 'tk_var', 'tk_n', 'tq', 't', 'dau', 'ketluan', 'nu']),
    ])
