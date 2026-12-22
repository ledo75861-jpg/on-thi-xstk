# Bài gộp hồi quy "Chi phí quảng cáo và doanh thu". Đáp án và phương án sai (tính từ đúng lỗi) do hq_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hq_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('b1', (), ['b1', 'b1_xy', 'b1_goc', 'b1_r', 'sxx', 'sxy_c']),
        ('sse', (), ['sse_d', 'syy', 'ssr', 'sse_d_sst', 'sse_d_ssr', 'sse_d_mse']),
        ('ktc0', (0.9,), ['k0', 'b0c', 'se0', 't0', 'e0', 'x2tb', 'nu', 'k0_1p', 'k0_tb2', 'k0_se1']),
        ('fkl', (), ['fk', 'fk_nguoc', 'fk_df', 'fk_ms', 'fk_sst', 'f', 'ng', 'dau', 'ketluan', 'nu']),
    ])
