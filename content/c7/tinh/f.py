# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


def tinh(bt):
    a = Anova(bt)
    ssb_kts = sum((x - a.tb) ** 2 for x in a.xb)  # quên nhân cỡ mẫu
    return {
        'bang': bang(bt),
        'ssb': lam_tron(a.ssb),
        'ssw': lam_tron(a.ssw),
        'd1': a.d1,
        'd2': a.d2,
        'f': lam_tron(a.f),
        'sai_ss': lam_tron(a.ssb / a.ssw),
        'sai_nghich': lam_tron(1 / a.f),
        'sai_df': lam_tron((a.ssb / a.k) / (a.ssw / a.N)),
        'sai_kts': lam_tron((ssb_kts / a.d1) / a.msw),
        'sai_sst': lam_tron(a.msb / (a.sst / a.d2)),
    }
