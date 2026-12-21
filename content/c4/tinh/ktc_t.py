# Khoảng tin cậy cho trung bình, chưa biết sigma, tổng thể chuẩn (dạng 2b).
from math import sqrt
from bang import z, t, lam_tron


def tinh(bt):
    n, xb, s, mu0, c = bt['n'], bt['xb'], bt['s'], bt['mu0'], bt['conf']
    a = round(1 - c, 4)
    tq, ta = t(round(a / 2, 4), n - 1), t(a, n - 1)
    za2, za = z(round(a / 2, 4)), z(a)
    se = s / sqrt(n)
    eps, eps1 = tq * se, ta * se
    return {
        'bac': n - 1,
        'tq': tq,
        'ta': ta,
        'za2': za2,
        'za': za,
        'se': lam_tron(se),
        'eps': lam_tron(eps),
        'can_duoi': lam_tron(xb - eps),
        'can_tren': lam_tron(xb + eps),
        'sai_z_duoi': lam_tron(xb - za2 * se),          # lỗi z-khi-n-nho
        'sai_z_tren': lam_tron(xb + za2 * se),
        'sai_tam_duoi': lam_tron(mu0 - eps),            # lỗi tam-p0
        'sai_tam_tren': lam_tron(mu0 + eps),
        'sai_s_duoi': lam_tron(xb - tq * s),            # lỗi s-thay-se
        'sai_s_tren': lam_tron(xb + tq * s),
        'sai_ta_duoi': lam_tron(xb - eps1),             # lỗi alpha-mot-phia-hai-phia
        'sai_ta_tren': lam_tron(xb + eps1),
        'mot_tren': lam_tron(xb + eps1),                # khoảng một phía "mu < cận trên"
        'mot_duoi': lam_tron(xb - eps1),
        'sai_mot_a2': lam_tron(xb + eps),               # lỗi alpha-2-mot-phia
        'sai_mot_z': lam_tron(xb + za * se),            # lỗi z-khi-n-nho (một phía)
        'sai_mot_s': lam_tron(xb + ta * s),             # lỗi s-thay-se (một phía)
    }
