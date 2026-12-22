# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


# Bảng ANOVA khuyết: biết trung bình bình phương giữa nhóm, SSW, bậc tự do tổng và số nhóm.
def tinh(bt):
    k, msb, ssw, dft = bt['k'], bt['msb'], bt['ssw'], bt['dft']
    d1 = k - 1
    d2 = dft - d1
    return {
        'd1': d1,
        'd2': d2,
        'msw': lam_tron(ssw / d2),
        'f': lam_tron(msb / (ssw / d2)),
        'sai_tong': lam_tron(msb / (ssw / dft)),
        'sai_ss': lam_tron(msb * d1 / ssw),
        'sai_ms': lam_tron(msb / ssw),
        'sai_k': lam_tron(msb / (ssw / (dft - k))),
    }
