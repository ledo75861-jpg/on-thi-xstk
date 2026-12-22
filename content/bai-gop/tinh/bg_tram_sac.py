# Bài gộp trạm sạc xe điện: trung bình từ bảng tần số (mẫu lớn, hai phía), khoảng tin cậy cho số lượt lỗi.
from math import sqrt
from bang import z, lam_tron
from kd_luyen import kl, so_sanh


def tinh(bt):
    xs, ns, mu0 = bt['x'], bt['dem'], bt['mu0']
    nB, mB, nC, mC, N = bt['nB'], bt['mB'], bt['nC'], bt['mC'], bt['N']
    n = sum(ns)
    xb = sum(x * k for x, k in zip(xs, ns)) / n
    ss = sum(k * (x - xb) ** 2 for x, k in zip(xs, ns))
    s, sh = sqrt(ss / (n - 1)), sqrt(ss / n)
    xb_bo = sum(xs) / len(xs)
    za2, za = z(0.025), z(0.05)
    zq = (xb - mu0) / (s / sqrt(n))

    def khoang(f, m, zz, e_tho=False):
        e = zz * (sqrt(f * (1 - f)) / m if e_tho else sqrt(f * (1 - f) / m))
        return lam_tron(N * (f - e)), lam_tron(N * (f + e))

    fB, fC = mB / nB, mC / nC
    cd, ct = khoang(fB, nB, za2)
    a_cd, a_ct = khoang(fB, nB, za)
    c_cd, c_ct = khoang(fB, nB, za2, e_tho=True)
    k_cd, k_ct = khoang(fC, nC, za2)
    bac_bo = abs(zq) > za2
    return {
        'n': n,
        'x1': xs[0], 'x2': xs[1], 'x3': xs[2], 'x4': xs[3], 'x5': xs[4],
        'k1': ns[0], 'k2': ns[1], 'k3': ns[2], 'k4': ns[3], 'k5': ns[4],
        'xb': lam_tron(xb), 's': lam_tron(s), 'fB': lam_tron(fB),
        'cd': cd, 'ct': ct, 'a_cd': a_cd, 'a_ct': a_ct, 'c_cd': c_cd, 'c_ct': c_ct, 'k_cd': k_cd, 'k_ct': k_ct,
        'zqs': lam_tron(zq),
        'z_hc': lam_tron((xb - mu0) / (sh / sqrt(n))),
        'z_s': lam_tron((xb - mu0) / s),
        'z_dau': lam_tron(-zq),
        'z_bo': lam_tron((xb_bo - mu0) / (s / sqrt(n))),
        'za': za, 'za2': za2,
        'kq': kl(bac_bo), 'kq_sai': kl(not bac_bo), 'kq_1': kl(abs(zq) > za),
        'kq_trai': kl(zq < -za), 'kq_phai': kl(zq > za),
        'dau': so_sanh(abs(zq), za2),
    }
