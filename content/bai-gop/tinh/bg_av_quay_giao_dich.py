# Bài gộp ANOVA "Thời gian giao dịch ở ba quầy". Đáp án và phương án sai (tính từ đúng lỗi) do av_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from av_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('ssw', (), ['ssw', 'ssw_ssb', 'ssw_ms', 'ssw_x2']),
        ('ktc1', (0,), ['kmot', 'msw', 'd2', 't', 'xi', 'ni', 'e', 'kmot_n', 'kmot_1p', 'kmot_rieng']),
        ('fkl', (), ['fkl', 'fkl_nguoc', 'fkl_ss', 'fkl_kn', 'fkl_df', 'f', 'ng', 'ssb', 'ssw', 'd1', 'd2', 'dau', 'ketluan']),
    ])
