# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


def tinh(bt):
    a = Anova(bt)
    return {'bang': bang(bt), 'ssw': lam_tron(a.ssw), 'd2': a.d2, 'msw': lam_tron(a.msw)}
