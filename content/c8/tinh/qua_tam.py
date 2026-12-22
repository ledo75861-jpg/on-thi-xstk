# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    b0, b1, n, sx = (bt[k] for k in ('b0', 'b1', 'n', 'sx'))
    xb = sx / n
    return {
        'xtb': lam_tron(xb),
        'ytb': lam_tron(b0 + b1 * xb),
        'kq': lam_tron(n * (b0 + b1 * xb)),
        'sai_ytb': lam_tron(b0 + b1 * xb),
        'sai_chan': lam_tron(b1 * sx),
        'sai_a': lam_tron(b0 + b1 * sx),
        'sai_dau': lam_tron(n * (b0 - b1 * xb)),
    }
