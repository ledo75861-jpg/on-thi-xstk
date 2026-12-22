# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    h = HoiQuy(bt)
    q = q_t(0.025, h.nu)
    bb, cbb = 'bác bỏ $H_0$', 'chưa bác bỏ $H_0$'

    def cau(v, nguong, dao=False):
        lon = abs(v) > nguong
        kl = (cbb if lon else bb) if dao else (bb if lon else cbb)
        return f'$|T| \\approx {so(abs(v))} {">" if lon else "<"} {so(nguong)}$: {kl}'

    tq = h.b0 / h.se0
    return {
        **tg(h),
        'bang': bang(bt),
        'b0': lam_tron(h.b0),
        'se': lam_tron(h.se0),
        'tqs': lam_tron(tq),
        'c': q,
        'kq': cau(tq, q),
        'sai_dao': cau(tq, q, True),
        'sai_se1': cau(h.b0 / h.se1, q),
        'sai_n': cau(h.b0 / (h.sig / sqrt(h.n)), q),
        'sai_t1': cau(h.b1 / h.se1, q),
    }
