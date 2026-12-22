# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


def tinh(bt):
    a = Anova(bt)
    i, j = bt['i'] - 1, bt['j'] - 1
    ni, nj = a.n[i], a.n[j]
    assert a.f > F(0.05, a.d1, a.d2) + 0.1, f'so sánh LSD khi F chưa bác bỏ: F = {a.f}'
    q = t(0.025, a.d2)
    se = a.se_hieu(i, j)
    sp = sqrt((a.ssj[i] + a.ssj[j]) / (ni + nj - 2))  # chỉ gộp hai nhóm đang so
    return {
        'bang': bang(bt),
        'msw': lam_tron(a.msw),
        'd2': a.d2,
        't': q,
        'lsd': lam_tron(q * se),
        'sai_z': lam_tron(z(0.025) * se),
        'sai_mot': lam_tron(t(0.05, a.d2) * se),
        'sai_sp': lam_tron(t(0.025, ni + nj - 2) * sp * sqrt(1 / ni + 1 / nj)),
        'sai_can': lam_tron(q * a.msw * (1 / ni + 1 / nj)),
    }
