# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    n, r2 = bt['n'], bt['r2']
    nu = n - 2
    f = r2 * nu / (1 - r2)
    c = F(0.05, 1, nu)
    bb, cbb = 'bác bỏ $H_0$', 'chưa bác bỏ $H_0$'

    def cau(v, nguong, dao=False):
        lon = v > nguong
        kl = (cbb if lon else bb) if dao else (bb if lon else cbb)
        return f'$F \\approx {so(v)} {">" if lon else "<"} {so(nguong)}$: {kl}'

    # Lỗi quên nhân bậc tự do; lỗi đảo bậc tự do khi tra bảng Fisher; lỗi tra nhầm bảng Student.
    f_ti = r2 / (1 - r2)
    return {
        'f': lam_tron(f),
        'c': c,
        'kq': cau(f, c),
        'sai_dao': cau(f, c, True),
        'sai_ti': cau(f_ti, c),
        'sai_bang': cau(f, F(0.05, nu, 1)),
        'sai_t': cau(f, q_t(0.025, nu)),
    }
