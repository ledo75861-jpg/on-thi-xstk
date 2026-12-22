# Bài gộp hồi quy "Đọc báo cáo hồi quy của cảm biến". Đáp án và phương án sai (tính từ đúng lỗi) do hq_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hq_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('ssr', (), ['ssr_d', 'ssr_d_sst', 'ssr_d_tich', 'ssr_d_r']),
        ('sig', (), ['sigd', 'sigd_n1', 'sigd_var', 'sigd_sst', 'sse', 'nu']),
        ('r', (), ['rd', 'rd_dau', 'rd_r2', 'rd_bu']),
        ('fkl', (), ['fk', 'fk_nguoc', 'fk_df', 'fk_ms', 'fk_sst', 'f', 'ng', 'dau', 'ketluan', 'nu']),
    ])
