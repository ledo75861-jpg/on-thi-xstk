# Ước lượng số cá: p = d / N, khoảng cho p rồi đổi sang N = d / p (hàm giảm nên cận đảo ngược).
from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    d, n, x, c = bt['d'], bt['n'], bt['x'], bt['conf']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    f = x / n
    se = sqrt(f * (1 - f) / n)
    e = za2 * se
    return {
        'f': lam_tron(f),
        'eps': lam_tron(e),
        'p_duoi': lam_tron(f - e),
        'p_tren': lam_tron(f + e),
        'n_duoi': round(d / (f + e)),
        'n_tren': round(d / (f - e)),
        'sai_ghep': round(d / (f - e)),                       # ghép cận dưới với cận dưới (ra cận trên)
        'sai_diem': round(d / f),                             # chỉ lấy điểm d / f
        'sai_nhan': round(d * (f - e)),                       # nhân thay vì chia
        'sai_za': round(d / (f + za * se)),                   # lỗi alpha-mot-phia-hai-phia
    }
