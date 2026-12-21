# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


def tinh(bt):
    k, N, f = bt['k'], bt['N'], bt['f']
    u = f * (k - 1)
    return {'d1': k - 1, 'd2': N - k, 'r2': lam_tron(u / (u + N - k))}
