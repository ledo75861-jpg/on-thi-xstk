# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


def tinh(bt):
    a = Anova(bt)
    tb0 = sum(a.xb) / a.k  # trung bình cộng của các trung bình
    return {
        'bang': bang(bt),
        'ssb': lam_tron(a.ssb),
        'tb': lam_tron(a.tb),
        'sai_kts': lam_tron(sum((x - a.tb) ** 2 for x in a.xb)),
        'sai_tb0': lam_tron(sum(n * (x - tb0) ** 2 for n, x in zip(a.n, a.xb))),
        'sai_msb': lam_tron(a.msb),
    }
