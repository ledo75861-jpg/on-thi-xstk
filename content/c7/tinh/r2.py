# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


def tinh(bt):
    a = Anova(bt)
    return {
        'bang': bang(bt),
        'ssb': lam_tron(a.ssb),
        'sst': lam_tron(a.sst),
        'r2': lam_tron(a.ssb / a.sst),
        'sai_ssw': lam_tron(a.ssw / a.sst),
        'sai_ti': lam_tron(a.ssb / a.ssw),
        'sai_ms': lam_tron(a.msb / (a.msb + a.msw)),
    }
