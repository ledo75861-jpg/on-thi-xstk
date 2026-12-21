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
        'ssr': lam_tron(h.ssr),
        'sse': lam_tron(h.sse),
        'kq': lam_tron(h.f),
        'sai_ti': lam_tron(h.ssr / h.sse),
        'sai_n1': lam_tron(h.ssr / (h.sse / (h.n - 1))),
        'sai_can': lam_tron(sqrt(h.f)),
        'sai_sst': lam_tron(h.sst / h.mse),
    }
