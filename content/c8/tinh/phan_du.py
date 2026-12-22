# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    h = HoiQuy(bt)
    x0, y0 = bt['x0'], bt['y0']
    du_doan = h.b0 + h.b1 * x0
    return {
        **tg(h),
        'bang': bang(bt),
        'b1': lam_tron(h.b1),
        'b0': lam_tron(h.b0),
        'du_doan': lam_tron(du_doan),
        'kq': lam_tron(y0 - du_doan),
        'sai_dau': lam_tron(du_doan - y0),
        'sai_tb': lam_tron(y0 - h.yb),
        'sai_chan': lam_tron(y0 - h.b1 * x0),
    }
