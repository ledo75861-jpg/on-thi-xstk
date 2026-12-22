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
        'sse': lam_tron(h.sse),
        'kq': lam_tron(h.sig),
        'sai_n1': lam_tron(sqrt(h.sse / (h.n - 1))),
        'sai_n': lam_tron(sqrt(h.sse / h.n)),
        'sai_ps': lam_tron(h.mse),
        'sai_y': lam_tron(sqrt(h.Syy / (h.n - 1))),
    }
