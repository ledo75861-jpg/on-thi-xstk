# Khoảng tin cậy cho tỷ lệ (dạng 1, n >= 30).
from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    n, x, c = bt['n'], bt['x'], bt['conf']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    f = x / n
    se = sqrt(f * (1 - f) / n)
    return {
        'f': lam_tron(f),
        'za2': za2,
        'za': za,
        'se': lam_tron(se),
        'eps': lam_tron(za2 * se),
        'eps1': lam_tron(za * se),
        'can_duoi': lam_tron(f - za2 * se),
        'can_tren': lam_tron(f + za2 * se),
        'za_duoi': lam_tron(f - za * se),
        'se_duoi': lam_tron(f - za2 * sqrt(f * (1 - f))), 'var_duoi': lam_tron(f - za2 * f * (1 - f) / n),
        'mot_trai': lam_tron(f - za * se),                 # khoảng bên trái (f - eps1; 1)
        'mot_phai': lam_tron(f + za * se),                 # khoảng bên phải (0; f + eps1)
        'sai_za': lam_tron(f + za * se),                   # lỗi alpha-mot-phia-hai-phia (cận trên)
        'sai_a2': lam_tron(f - za2 * se),                  # lỗi alpha-2-mot-phia (cận dưới)
        'sai_se': lam_tron(f + za2 * sqrt(f * (1 - f))),   # lỗi s-thay-se: quên chia n
        'sai_var': lam_tron(f + za2 * f * (1 - f) / n),    # quên căn
        'sai_tu': lam_tron(f - za * sqrt(0.25 / n)),       # dùng 1/4 thay f(1 - f)
        'sai_tu_phai': lam_tron(f + za * sqrt(0.25 / n)),
    }
