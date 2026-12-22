# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    h = HoiQuy(bt)
    b_goc = h.sxy / h.sx2
    return {
        'bang': bang(bt),
        **tg(h),
        'xtb': lam_tron(h.xb),
        'ytb': lam_tron(h.yb),
        'b1': lam_tron(h.b1),
        'b0': lam_tron(h.b0),
        'sai_b1_xy': lam_tron(h.Sxy / h.Syy),
        'sai_b1_goc': lam_tron(b_goc),
        'sai_b1_r': lam_tron(h.r),
        'sai_b0_dau': lam_tron(h.yb + h.b1 * h.xb),
        'sai_b0_goc': lam_tron(h.yb - b_goc * h.xb),
        'sai_b0_dao': lam_tron(h.xb - h.b1 * h.yb),
        'sai_b0_tong': lam_tron((h.sy - h.b1 * h.xb) / h.n),
    }
