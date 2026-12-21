# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


def tinh(bt):
    a = Anova(bt)
    i, j = bt['i'] - 1, bt['j'] - 1
    ni, nj = a.n[i], a.n[j]
    d = a.xb[i] - a.xb[j]
    al = 1 - bt['conf']
    al2 = round(al / 2, 4)
    al1 = round(al, 4)
    q = t(al2, a.d2)
    se = a.se_hieu(i, j)
    sp = sqrt((a.ssj[i] + a.ssj[j]) / (ni + nj - 2))

    def kh(e):
        return khoang(d - e, d + e)

    return {
        'bang': bang(bt),
        'msw': lam_tron(a.msw),
        'd2': a.d2,
        't': q,
        'dxb': lam_tron(d),
        'eps': lam_tron(q * se),
        'kq': kh(q * se),
        'sai_sp': kh(t(al2, ni + nj - 2) * sp * sqrt(1 / ni + 1 / nj)),
        'sai_z': kh(z(al2) * se),
        'sai_mot': kh(t(al1, a.d2) * se),
        'sai_can': kh(q * a.msw * (1 / ni + 1 / nj)),
        'sai_dau': khoang(-d - q * se, -d + q * se),
        # cận dưới, cho câu điền số
        'duoi': lam_tron(d - q * se),
    }
