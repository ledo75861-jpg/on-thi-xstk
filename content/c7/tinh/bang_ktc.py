# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


# Khoảng tin cậy của hiệu khi chỉ biết SSW, số nhóm, tổng số quan sát và hai trung bình.
def tinh(bt):
    ssw, k, N, ni, nj, xi, xj = (bt[x] for x in ('ssw', 'k', 'N', 'ni', 'nj', 'xi', 'xj'))
    d = xi - xj
    msw = ssw / (N - k)
    he = 1 / ni + 1 / nj
    q = t(0.025, N - k)

    def kh(e):
        return khoang(d - e, d + e)

    return {
        'msw': lam_tron(msw),
        'd2': N - k,
        't': q,
        'eps': lam_tron(q * sqrt(msw * he)),
        'kq': kh(q * sqrt(msw * he)),
        'sai_ssw': kh(q * sqrt(ssw * he)),
        'sai_bac': kh(t(0.025, ni + nj - 2) * sqrt(ssw / (ni + nj - 2) * he)),
        'sai_z': kh(z(0.025) * sqrt(msw * he)),
        'sai_mot': kh(t(0.05, N - k) * sqrt(msw * he)),
    }
