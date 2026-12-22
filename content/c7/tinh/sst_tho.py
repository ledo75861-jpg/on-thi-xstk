# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


def tinh(bt):
    a = Anova(bt)
    du = [x for d in bt['d'] for x in tach(d)]
    return {
        'bang': bang(bt),
        'sst': lam_tron(a.sst),
        'ssb': lam_tron(a.ssb),
        'ssw': lam_tron(a.ssw),
        'sai_var': lam_tron(a.sst / (a.N - 1)),
        'sai_tong': lam_tron(sum(x * x for x in du)),
    }
