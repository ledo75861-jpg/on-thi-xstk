# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    b0, b1, v, x0, c = (bt[k] for k in ('b0', 'b1', 'ps', 'x0', 'c'))
    mu = b0 + b1 * x0
    sd = sqrt(v)
    zc = lam_tron((c - mu) / sd, 2)
    if abs(zc - (c - mu) / sd) > 1e-9:
        raise ValueError(f'z = {(c - mu) / sd} không tròn 2 chữ số')
    return {
        'mu': lam_tron(mu),
        'sd': lam_tron(sd),
        'zc': zc,
        'kq': lam_tron(1 - phi(zc)),
        'sai_duoi': phi(zc),
        'sai_ps': lam_tron(1 - phi(lam_tron((c - mu) / v, 2))),
        'sai_nua': lam_tron(abs(phi(zc) - 0.5)),
        'sai_hai': lam_tron(2 * min(phi(zc), 1 - phi(zc))),
    }
