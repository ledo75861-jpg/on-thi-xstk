# Bài gộp hồi quy "Tuổi máy nén và chi phí bảo trì". Đáp án và phương án sai (tính từ đúng lỗi) do hq_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hq_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('b0', (), ['b0', 'b0_dau', 'b0_goc', 'b0_nguoc', 'b1c', 'xtb', 'ytb']),
        ('ssr', (), ['ssr_d', 'ssr_d_sst', 'ssr_d_sse', 'ssr_d_sxy', 'syy']),
        ('fkl', (), ['fk', 'fk_nguoc', 'fk_df', 'fk_ms', 'fk_sst', 'f', 'ng', 'dau', 'ketluan', 'nu']),
    ])
