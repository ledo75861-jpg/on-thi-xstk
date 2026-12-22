# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    b0, b1, r2, c, d = (bt[k] for k in ('b0', 'b1', 'r2', 'c', 'd'))

    def cau(a1, a0, q=r2):
        return f'$\\hat\\beta_1 = {so(a1)}$, $\\hat\\beta_0 = {so(a0)}$, $R^2 = {so(q)}$'

    return {
        'kq': cau(b1 * c * d, b0 * c),
        'sai_x': cau(b1 * c / d, b0 * c),
        'sai_chan': cau(b1 * c * d, b0),
        'sai_cd': cau(b1 * c * d, b0 * c * d),
        'sai_quen': cau(b1 * c, b0 * c),
    }
