# Bài gộp ba chi nhánh. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt, ceil
from bang import z, lam_tron


def kl(bac_bo):
    return 'bác bỏ' if bac_bo else 'chưa bác bỏ'


def tinh(bt):
    nY, xbY, sY, xY = bt['nY'], bt['xbY'], bt['sY'], bt['xY']
    mu0, c, sg, d = bt['mu0'], bt['conf'], bt['sg'], bt['d']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    se = sY / sqrt(nY)
    zq = (xbY - mu0) / se
    z05 = z(0.05)
    khoang = lambda tam, e: (lam_tron(tam - e), lam_tron(tam + e))
    cd, ct = khoang(xbY, za2 * se)
    za_cd, za_ct = khoang(xbY, za * se)
    s_cd, s_ct = khoang(xbY, za2 * sY)
    tam_cd, tam_ct = khoang(mu0, za2 * se)
    return {
        'fX': lam_tron(bt['xX'] / bt['nX']), 'fY': lam_tron(xY / nY), 'fZ': lam_tron(bt['xZ'] / bt['nZ']),
        'se': lam_tron(se), 'za2': za2, 'za': za,
        'cd': cd, 'ct': ct, 'za_cd': za_cd, 'za_ct': za_ct, 's_cd': s_cd, 's_ct': s_ct, 'tam_cd': tam_cd, 'tam_ct': tam_ct,
        'n': ceil((za2 * sg / d) ** 2),
        'n_za': ceil((za * sg / d) ** 2),
        'n_can': ceil(za2 * sg / d),
        'n_dai': ceil((za2 * sg / (d / 2)) ** 2),
        'zqs': lam_tron(zq),
        'z_s': lam_tron((xbY - mu0) / sY),
        'z_can': lam_tron((xbY - mu0) / (sY / nY)),
        'z_dau': lam_tron(-zq),
        'z05': z05,
        'kq': kl(zq > z05), 'kq_sai': kl(not zq > z05),
        'kq_s': kl((xbY - mu0) / sY > z05), 'kq_can': kl((xbY - mu0) / (sY / nY) > z05), 'kq_dau': kl(-zq > z05),
        'dau': '>' if zq > z05 else '<',
    }
