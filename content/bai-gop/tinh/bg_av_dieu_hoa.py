# Bài gộp ANOVA "Điện năng tiêu thụ của ba loại điều hoà". Đáp án và phương án sai (tính từ đúng lỗi) do av_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from av_chung import bang_khuyet, tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('sst_khuyet', (), ['sst', 'sst_ms', 'sst_msms', 'sst_tich', 'ssb', 'd1']),
        ('f_khuyet', (), ['f', 'f_ss', 'f_ssb', 'f_df', 'msw', 'd2']),
        ('ktc', (0, 1), ['ktc', 'msw', 'd2', 't', 'hieu', 'e', 'ktc_1p', 'ktc_ssw', 'ktc_mot']),
        ('capkl', (1, 2), ['ck', 'ck_nguoc', 'ck_1p', 'ck_mot', 'ck_can', 'msw', 'd2', 't', 'lsd_c', 'hieu_c', 'dau', 'ketluan']),
    ], ve=bang_khuyet)
