# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    h = HoiQuy(bt)
    al = round((1 - bt['conf']) / 2, 4)
    q = q_t(al, h.nu)

    def kh(e, tam=h.b1):
        return khoang(tam, e)

    return {
        **tg(h),
        'bang': bang(bt),
        'b1': lam_tron(h.b1),
        'sse': lam_tron(h.sse),
        't': q,
        'se': lam_tron(h.se1),
        'kq': kh(q * h.se1),
        'sai_a': kh(q_t(round(2 * al, 4), h.nu) * h.se1),
        'sai_z': kh(z(al) * h.se1),
        'sai_n': kh(q * h.sig / sqrt(h.n)),
        'sai_se0': kh(q * h.se0),
        'sai_mse': kh(q * sqrt(h.mse / h.Sxx * h.sig)),
    }
