# Bài gộp tỷ lệ mua lại. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from bang import z, lam_tron


def kl(bac_bo):
    return 'bác bỏ' if bac_bo else 'chưa bác bỏ'


def tinh(bt):
    nY, xY, p0 = bt['nY'], bt['xY'], bt['p0']
    f = xY / nY
    se0 = sqrt(p0 * (1 - p0) / nY)
    zq = (f - p0) / se0
    z1, z2 = z(0.05), z(0.025)
    return {
        'fX': lam_tron(bt['xX'] / bt['nX']), 'fY': lam_tron(f), 'fZ': lam_tron(bt['xZ'] / bt['nZ']),
        'np0': lam_tron(nY * p0), 'n1p0': lam_tron(nY * (1 - p0)),
        'zqs': lam_tron(zq),
        'sai_f': lam_tron((f - p0) / sqrt(f * (1 - f) / nY)),
        'sai_dau': lam_tron(-zq),
        'sai_khong_can': lam_tron((f - p0) / sqrt(p0 * (1 - p0))),
        'z1': z1, 'z2': z2,
        'kq': kl(abs(zq) > z2), 'kq_sai': kl(not abs(zq) > z2), 'kq_z1': kl(abs(zq) > z1), 'kq_phai': kl(zq > z1),
    }
