# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


def tinh(bt):
    a = Anova(bt)
    i = bt['i'] - 1
    n, xb = a.n[i], a.xb[i]
    al2 = round((1 - bt['conf']) / 2, 4)
    q = t(al2, a.d2)
    s = sqrt(a.ssj[i] / (n - 1))

    def kh(e):
        return khoang(xb - e, xb + e)

    return {
        'bang': bang(bt),
        'msw': lam_tron(a.msw),
        'd2': a.d2,
        't': q,
        'eps': lam_tron(q * sqrt(a.msw / n)),
        'kq': kh(q * sqrt(a.msw / n)),
        'sai_rieng': kh(t(al2, n - 1) * s / sqrt(n)),
        'sai_z': kh(z(al2) * sqrt(a.msw / n)),
        'sai_N': kh(q * sqrt(a.msw / a.N)),
        'sai_se': kh(q * sqrt(a.msw)),
    }
