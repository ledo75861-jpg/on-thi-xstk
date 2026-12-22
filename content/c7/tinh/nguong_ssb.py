# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


# SSB nhỏ nhất để bác bỏ H0 khi giữ nguyên SSW.
def tinh(bt):
    k, N, ssw = bt['k'], bt['N'], bt['ssw']
    d1, d2 = k - 1, N - k
    c = F(0.05, d1, d2)
    return {
        'd1': d1,
        'd2': d2,
        'c': c,
        'msw': lam_tron(ssw / d2),
        'nguong': lam_tron(c * d1 * ssw / d2),
        'sai_ms': lam_tron(c * ssw / d2),
        'sai_ss': lam_tron(c * ssw),
        'sai_bac': lam_tron(c * k * ssw / N),
        'sai_dao': lam_tron(F(0.05, d2, d1) * d1 * ssw / d2),
    }
