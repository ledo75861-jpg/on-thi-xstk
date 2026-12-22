# Bài gộp ANOVA "Độ nhám bề mặt khi tiện bằng ba loại dao". Đáp án và phương án sai (tính từ đúng lỗi) do av_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from av_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('mien', (), ['mien', 'mien_dao', 'mien_k', 'mien_n', 'mien_t', 'ng', 'd1', 'd2']),
        ('ktc', (1, 2), ['ktc', 'msw', 'd2', 't', 'hieu', 'e', 'ktc_1p', 'ktc_2n', 'ktc_mot', 'ktc_can']),
        ('fkl', (), ['fkl', 'fkl_nguoc', 'fkl_ss', 'fkl_kn', 'fkl_df', 'f', 'ng', 'ssb', 'ssw', 'd1', 'd2', 'dau', 'ketluan']),
    ])
