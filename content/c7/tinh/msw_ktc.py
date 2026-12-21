# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


# Đi ngược: từ khoảng tin cậy 95% của một hiệu, tìm MSW.
def tinh(bt):
    ni, nj, k, N, lo, hi = (bt[x] for x in ('ni', 'nj', 'k', 'N', 'lo', 'hi'))
    e = (hi - lo) / 2
    he = 1 / ni + 1 / nj
    q = t(0.025, N - k)
    return {
        'd2': N - k,
        't': q,
        'eps': lam_tron(e),
        'msw': lam_tron((e / q) ** 2 / he),
        'sai_dai': lam_tron(((hi - lo) / q) ** 2 / he),
        'sai_z': lam_tron((e / z(0.025)) ** 2 / he),
        'sai_mot': lam_tron((e / t(0.05, N - k)) ** 2 / he),
        'sai_can': lam_tron(e / q / sqrt(he)),
    }
