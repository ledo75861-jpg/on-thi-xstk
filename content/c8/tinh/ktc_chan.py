# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    if 'sse' in bt:
        # Đề cho sẵn hệ số chặn, SSE và các tổng của x.
        n, sx, sx2, b0, sse = (bt[k] for k in ('n', 'sx', 'sx2', 'b0', 'sse'))
        xb, x2b = sx / n, sx2 / n
        sxx = sx2 - sx * sx / n
        out = {}
    else:
        h = HoiQuy(bt)
        n, b0, sse, xb, x2b, sxx = h.n, h.b0, h.sse, h.xb, h.sx2 / h.n, h.Sxx
        out = {**tg(h),
        'bang': bang(bt), 'b0_c': lam_tron(b0), 'sse_c': lam_tron(sse)}
    al = round((1 - bt['conf']) / 2, 4)
    q = q_t(al, n - 2)
    sig = sqrt(sse / (n - 2))
    se = sig * sqrt(x2b / sxx)

    def kh(e):
        return khoang(b0, e)

    out.update({
        't': q,
        'sxx': lam_tron(sxx),
        'se': lam_tron(se),
        'eps': lam_tron(q * se),
        'kq': kh(q * se),
        'sai_n': kh(q * sig / sqrt(n)),
        'sai_xb': kh(q * sig * sqrt(xb * xb / sxx)),
        'sai_se1': kh(q * sig / sqrt(sxx)),
        'sai_a': kh(q_t(round(2 * al, 4), n - 2) * se),
        'sai_z': kh(z(al) * se),
    })
    return out
