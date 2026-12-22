# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    h = HoiQuy(bt)
    return {
        **tg(h),
        'bang': bang(bt),
        'sst': lam_tron(h.sst),
        'ssr': lam_tron(h.ssr),
        'sse': lam_tron(h.sse),
        'b1': lam_tron(h.b1),
        'sai_mse': lam_tron(h.mse),
        'sai_bsxx': lam_tron(h.sst - h.b1 * h.Sxx),
        'sai_hc': lam_tron((h.n - 1) / h.n * h.ssr),
        'sai_r1': lam_tron(abs(h.r) * h.sst),
    }
