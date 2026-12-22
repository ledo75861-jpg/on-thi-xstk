# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    h = HoiQuy(bt)
    goc = h.sxy * h.sxy / (h.sx2 * h.sy2)
    return {
        **tg(h),
        'bang': bang(bt),
        'kq': lam_tron(h.r2),
        'sai_r': lam_tron(abs(h.r)),
        'sai_sse': lam_tron(h.sse / h.sst),
        'sai_goc': lam_tron(goc),
        'sai_sst0': lam_tron(h.ssr / h.sy2),
    }
