# Bài gộp ANOVA "Độ thấm nước của vải theo ba cách xử lý". Đáp án và phương án sai (tính từ đúng lỗi) do av_chung.py tính.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from av_chung import tinh_bai  # noqa: E402


def tinh(bt):
    return tinh_bai(bt, [
        ('f', (), ['f', 'ssb', 'ssw', 'd1', 'd2', 'f_ss', 'f_df', 'f_kn', 'f_nguoc']),
        ('dich', (1, 4), ['dich', 'dich_cu', 'dich_cong', 'dich_c2', 'dich_m', 'tb_cu', 'tb_moi']),
        ('cap', (), ['cap', 'cap_1', 'cap_2', 'cap_3', 'cap_4', 'msw', 'd2', 't', 'h12', 'l12', 'h13', 'l13', 'h23', 'l23']),
    ])
