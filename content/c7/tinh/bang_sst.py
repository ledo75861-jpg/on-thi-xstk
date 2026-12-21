# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


# Đi ngược bảng ANOVA: biết F, MSW, số nhóm và tổng số quan sát, tìm SST.
def tinh(bt):
    k, N, f, msw = bt['k'], bt['N'], bt['f'], bt['msw']
    ssb = f * msw * (k - 1)
    ssw = msw * (N - k)
    return {
        'ssb': lam_tron(ssb),
        'ssw': lam_tron(ssw),
        'sst': lam_tron(ssb + ssw),
        'sai_bac': lam_tron(f * msw * k + msw * N),
        'sai_ms': lam_tron(f * msw + msw),
        'sai_N': lam_tron(ssb + msw * (N - 1)),
        'sai_f': lam_tron(f * (k - 1) + msw * (N - k)),
    }
