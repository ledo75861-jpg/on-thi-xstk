# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    h = HoiQuy(bt)
    r = lam_tron(h.r)
    goc = h.sxy / sqrt(h.sx2 * h.sy2)
    muc = muc_tuong_quan(h.r)
    thu_tu = ['rất yếu hoặc không có', 'yếu', 'trung bình', 'mạnh']
    khac = thu_tu[thu_tu.index(muc) - 1] if thu_tu.index(muc) else thu_tu[1]

    def cau(v, m):
        return f'$r \\approx {so(v)}$, quan hệ tuyến tính {m}'

    return {
        **tg(h),
        'bang': bang(bt),
        'r': r,
        'muc': muc,
        'kq': cau(h.r, muc),
        'sai_r2': cau(h.r2, muc_tuong_quan(h.r2)),
        'sai_muc': cau(h.r, khac),
        'sai_dau': cau(-h.r, muc),
        'sai_goc': cau(goc, muc_tuong_quan(goc)),
    }
