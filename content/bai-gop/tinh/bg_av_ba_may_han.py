# Bài gộp ANOVA "Độ bền kéo của mối hàn từ ba máy". Đáp án và phương án sai (tính từ đúng lỗi) do av_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from av_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('ssb', (), ['ssb', 'ssb_kn', 'ssb_ms', 'ssb_ssw']),
        ('f', (), ['f', 'ssb', 'ssw', 'd1', 'd2', 'f_ss', 'f_df', 'f_kn']),
        ('cap', (), ['cap', 'cap_1', 'cap_2', 'cap_3', 'cap_4', 'msw', 'd2', 't', 'h12', 'l12', 'h13', 'l13', 'h23', 'l23']),
    ])
