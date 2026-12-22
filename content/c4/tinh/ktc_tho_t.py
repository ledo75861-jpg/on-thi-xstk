# Khoảng tin cậy cho trung bình từ dữ liệu thô (tổng thể chuẩn, chưa biết sigma).
from math import sqrt
from bang import z, t, lam_tron


def tinh(bt):
    xs, c = bt['xs'], bt['conf']
    n = len(xs)
    xb = sum(xs) / n
    sxx = sum((x - xb) ** 2 for x in xs)
    s, sh = sqrt(sxx / (n - 1)), sqrt(sxx / n)
    a = round(1 - c, 4)
    tq, za2 = t(round(a / 2, 4), n - 1), z(round(a / 2, 4))
    eps = tq * s / sqrt(n)
    return {
        'n': n,
        'bac': n - 1,
        'xb': lam_tron(xb),
        's': lam_tron(s),
        's6': round(s, 6),                               # đủ chữ số để bấm máy lại ra đúng kết quả
        'sh': lam_tron(sh),
        'tq': tq,
        'za2': za2,
        'eps': lam_tron(eps),
        'can_tren': lam_tron(xb + eps),
        'can_duoi': lam_tron(xb - eps),
        'sh_duoi': lam_tron(xb - tq * sh / sqrt(n)), 'z_duoi': lam_tron(xb - za2 * s / sqrt(n)), 's_duoi': lam_tron(xb - tq * s),
        'sai_sh': lam_tron(xb + tq * sh / sqrt(n)),      # dùng độ lệch chuẩn chưa hiệu chỉnh
        'sai_z': lam_tron(xb + za2 * s / sqrt(n)),       # lỗi z-khi-n-nho
        'sai_s': lam_tron(xb + tq * s),                  # lỗi s-thay-se
    }
