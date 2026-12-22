# Bài gộp ANOVA "Thời gian sạc đầy của ba bộ sạc". Đáp án và phương án sai (tính từ đúng lỗi) do av_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from av_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('sst', (), ['sst', 'sst_ssb', 'sst_ssw', 'sst_ms', 'sst_kn']),
        ('lsd', (0, 1), ['lsd', 'msw', 'd2', 't', 'lsd_1p', 'lsd_2n', 'lsd_mot']),
        ('fkl', (), ['fkl', 'fkl_nguoc', 'fkl_ss', 'fkl_kn', 'fkl_df', 'f', 'ng', 'ssb', 'ssw', 'd1', 'd2', 'dau', 'ketluan']),
    ])
