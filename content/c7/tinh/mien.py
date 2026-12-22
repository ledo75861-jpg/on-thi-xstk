# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


def tinh(bt):
    k, N = bt['k'], bt['N']
    d1, d2 = k - 1, N - k
    return {
        'd1': d1,
        'd2': d2,
        'c': F(0.05, d1, d2),
        'sai_k': F(0.05, k, d2),
        'sai_N': F(0.05, d1, N - 1),
        'sai_dao': F(0.05, d2, d1),
    }
