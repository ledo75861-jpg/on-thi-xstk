# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


def tinh(bt):
    a = Anova(bt)
    s = bt['s']
    return {
        'bang': bang(bt),
        'ssw': lam_tron(a.ssw),
        'sai_n': lam_tron(sum(n * x * x for n, x in zip(a.n, s))),
        'sai_s': lam_tron(sum((n - 1) * x for n, x in zip(a.n, s))),
        'sai_ssb': lam_tron(a.ssb),
        'sai_msw': lam_tron(a.msw),
    }
