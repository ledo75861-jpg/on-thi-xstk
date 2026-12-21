# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    h = HoiQuy(bt)
    k = bt['k']

    def cau(v):
        return f'{"tăng" if v > 0 else "giảm"} khoảng {so(abs(v))}'

    return {
        **tg(h),
        'bang': bang(bt),
        'b1': lam_tron(h.b1),
        'b0': lam_tron(h.b0),
        'kq': cau(h.b1 * k),
        'sai_chan': cau(h.b0 + h.b1 * k),
        'sai_1': cau(h.b1),
        'sai_dau': cau(-h.b1 * k),
        'sai_xy': cau(h.Sxy / h.Syy * k),
    }
