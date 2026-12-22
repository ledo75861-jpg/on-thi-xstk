# Bài gộp máy quét mã: so sánh theo cặp (dữ liệu thô) và KTC hiệu hai tỷ lệ.
from math import sqrt
from bang import z, t, lam_tron
from kd_chung import kl, dau, dac_trung


def tinh(bt):
    cu, moi = bt['cu'], bt['moi']
    n = len(cu)
    d = [a - b for a, b in zip(cu, moi)]
    db, sd, sdh = dac_trung(d)
    tq = db / (sd / sqrt(n))
    xc, sc, _ = dac_trung(cu)
    xm, sm, _ = dac_trung(moi)
    n1, m1, n2, m2 = bt['n1'], bt['m1'], bt['n2'], bt['m2']
    f1, f2 = m1 / n1, m2 / n2
    za2, za = z(0.025), z(0.05)
    se = sqrt(f1 * (1 - f1) / n1 + f2 * (1 - f2) / n2)
    se_cong = sqrt(f1 * (1 - f1) / n1) + sqrt(f2 * (1 - f2) / n2)
    khoang = lambda tam, e: (lam_tron(tam - e), lam_tron(tam + e))
    cd, ct = khoang(f1 - f2, za2 * se)
    w_cd, w_ct = khoang(f1 - f2, za2 * se_cong)
    a_cd, a_ct = khoang(f1 - f2, za * se)
    r_cd, r_ct = khoang(f2 - f1, za2 * se)
    tc, tc_df = t(0.05, n - 1), t(0.05, 2 * n - 2)
    bac_bo = tq > tc
    return {
        'cap': ', '.join(f'({a:g}; {b:g})' for a, b in zip(cu, moi)), 'so_nv': n, 'bac': n - 1,
        'db': lam_tron(db), 'sd': lam_tron(sd),
        'cd': cd, 'ct': ct, 'w_cd': w_cd, 'w_ct': w_ct, 'a_cd': a_cd, 'a_ct': a_ct, 'r_cd': r_cd, 'r_ct': r_ct,
        'tqs': lam_tron(tq),
        't_dl': lam_tron((xc - xm) / sqrt((sc * sc + sm * sm) / n)),
        't_s': lam_tron(db / sd),
        't_hc': lam_tron(db / (sdh / sqrt(n))),
        't_can': lam_tron(db / (sd / n)),
        'tc': tc, 'tc_df': tc_df, 'bac2': 2 * n - 2, 'zc': za,
        'kq': kl(bac_bo), 'kq_sai': kl(not bac_bo),
        'kq_df': kl(tq > tc_df), 'kq_trai': kl(tq < -tc), 'kq_z': kl(tq > za),
        'dau': dau(tq, tc),
    }
