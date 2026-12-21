# Script tính số của chương 5. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from math import sqrt
from decimal import Decimal, ROUND_HALF_UP
from bang import z, t, phi, lam_tron


def lam2(x):
    """Làm tròn 2 chữ số thập phân theo quy tắc thông thường (như tra bảng chuẩn)."""
    return float(Decimal(repr(float(x))).quantize(Decimal('0.01'), ROUND_HALF_UP))


def tinh(bt):
    nA, xA, xbA, sA = bt['nA'], bt['xA'], bt['xbA'], bt['sA']
    nB, xB, xbB, sB = bt['nB'], bt['xB'], bt['xbB'], bt['sB']
    nC, xC = bt['nC'], bt['xC']
    mu0, p0 = bt['mu0'], bt['p0']
    d = xbB - mu0
    tq = d / (sB / sqrt(nB))
    bac_bo = tq < -t(0.05, nB - 1)
    return {
        'fA': lam_tron(xA / nA),
        'fB': lam_tron(xB / nB),
        'fC': lam_tron(xC / nC),
        'bacA': nA - 1,
        'bacB': nB - 1,
        'ntong': nA + nB + nC,
        'np0B': lam_tron(nB * p0),
        'n1p0B': lam_tron(nB * (1 - p0)),
        'nfB': lam_tron(xB),
        'tqs': lam_tron(tq),
        'sai_s': lam_tron(d / sB),                                   # lỗi s-thay-se
        'sai_var': lam_tron(d / (sB * sB / sqrt(nB))),               # dùng s^2 thay s
        'sai_dau': lam_tron(-tq),                                    # đảo hiệu
        'sai_A': lam_tron((xbA - mu0) / (sA / sqrt(nA))),            # đọc nhầm dòng xưởng A
        'tc': t(0.05, nB - 1),
        'zc': z(0.05),
        'mtc': -t(0.05, nB - 1),
        'mzc': -z(0.05),
        'mtc2': -t(0.025, nB - 1),                                    # lỗi alpha-2-mot-phia
        'kq': 'bác bỏ' if bac_bo else 'chưa bác bỏ',
        'kq_sai': 'chưa bác bỏ' if bac_bo else 'bác bỏ',
        'dau': '<' if bac_bo else '>',
        'h_dung': '$H_1$' if bac_bo else '$H_0$',                     # phương án "chứng minh được ... đúng"
    }
