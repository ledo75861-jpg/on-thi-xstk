# Khoảng tin cậy cho số phần tử có tính chất đang xét trong N phần tử: N nhân khoảng của tỷ lệ.
from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    n, x, N, c = bt['n'], bt['x'], bt['N'], bt['conf']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    f = x / n
    se = sqrt(f * (1 - f) / n)
    return {
        'f': lam_tron(f),
        'eps': lam_tron(za2 * se),
        'p_duoi': lam_tron(f - za2 * se),
        'p_tren': lam_tron(f + za2 * se),
        'so_duoi': round(N * (f - za2 * se)),
        'so_tren': round(N * (f + za2 * se)),
        'sai_khong_nhan': lam_tron(f - za2 * se),              # quên nhân N
        'sai_nhan_eps': round(N * f - za2 * se),               # chỉ nhân N vào f, quên nhân vào eps
        'sai_za': round(N * (f - za * se)),                    # lỗi alpha-mot-phia-hai-phia
        'sai_tren': round(N * (f + za2 * se)),                 # lấy cận trên thay cận dưới
    }
