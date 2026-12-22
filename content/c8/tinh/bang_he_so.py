# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    n, b0, se0, b1, se1 = (bt[k] for k in ('n', 'b0', 'se0', 'b1', 'se1'))
    al = round((1 - bt['conf']) / 2, 4)
    q = q_t(al, n - 2)
    return {
        't': q,
        'kq': khoang(b1, q * se1),
        'sai_se0': khoang(b1, q * se0),
        'sai_a': khoang(b1, q_t(round(2 * al, 4), n - 2) * se1),
        'sai_z': khoang(b1, z(al) * se1),
        'sai_can': khoang(b1, q * se1 / sqrt(n)),
    }
