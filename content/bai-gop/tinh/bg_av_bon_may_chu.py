# Bài gộp ANOVA "Thời gian phản hồi của bốn máy chủ". Đáp án và phương án sai (tính từ đúng lỗi) do av_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from av_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('msw', (), ['msw', 'msw_hc', 'msw_n', 'msw_tb', 'msw_can']),
        ('mien', (), ['mien', 'mien_dao', 'mien_k', 'mien_n', 'mien_t', 'ng', 'd1', 'd2']),
        ('f', (), ['f', 'ssb', 'ssw', 'd1', 'd2', 'f_ss', 'f_df', 'f_kn', 'f_nguoc']),
        ('capkl', (1, 3), ['ck', 'ck_nguoc', 'ck_1p', 'ck_mot', 'ck_can', 'msw', 'd2', 't', 'lsd_c', 'hieu_c', 'dau', 'ketluan']),
    ])
