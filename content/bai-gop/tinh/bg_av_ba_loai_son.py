# Bài gộp ANOVA "Thời gian khô của ba loại sơn". Đáp án và phương án sai (tính từ đúng lỗi) do av_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from av_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('msw_ktc', (), ['ktc_cho', 'hieu', 'msw', 'msw_z', 'msw_1p', 'msw_dai', 't', 'd2']),
        ('ktc1', (2,), ['kmot', 'msw', 'd2', 't', 'xi', 'ni', 'e', 'kmot_n', 'kmot_1p', 'kmot_can']),
        ('fkl', (), ['fkl', 'fkl_nguoc', 'fkl_ss', 'fkl_kn', 'fkl_df', 'f', 'ng', 'ssb', 'ssw', 'd1', 'd2', 'dau', 'ketluan']),
    ])
