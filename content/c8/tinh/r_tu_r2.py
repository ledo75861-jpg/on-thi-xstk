# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    r2, b1 = bt['r2'], bt['b1']
    dau = 1 if b1 > 0 else -1
    r = dau * sqrt(r2)
    return {
        'kq': lam_tron(r),
        'sai_dau': lam_tron(-r),
        'sai_r2': lam_tron(dau * r2),
        'sai_r2d': lam_tron(-dau * r2),
        'sai_mu': lam_tron(dau * r2 * r2),
    }
