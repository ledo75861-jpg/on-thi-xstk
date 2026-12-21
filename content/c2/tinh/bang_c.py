"""Bảng 2 x 3 có một ô chưa biết c (hàng X = 1, cột Y = 2); X thuộc {0, 1}, Y thuộc {0, 1, 2}."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    p00, p01, p02, p10, p11 = (bt[k] for k in ('p00', 'p01', 'p02', 'p10', 'p11'))
    c = 1 - (p00 + p01 + p02 + p10 + p11)
    assert c > 0.01
    px1 = p10 + p11 + c
    py1, py2 = p01 + p11, p02 + c
    EY = py1 + 2 * py2
    EXY = p11 + 2 * c
    ge1 = p11 + c
    cov = EXY - px1 * EY
    return {
        'c': so(c),
        # P(X = 0 | Y = 2)
        'dk2': so(p02 / py2), 'dk2_chia': so(p02), 'dk2_dao': so(p02 / (p00 + p01 + p02)), 'dk2_le': so(p00 + p01 + p02),
        # P(Y >= 1 | X = 1)
        'dk': so(ge1 / px1), 'dk_chia': so(ge1), 'dk_bo': so(p11 / (p10 + p11)),
        'dk_le': so(py1 + py2), 'dk_dao': so(ge1 / (py1 + py2)),
        # E(XY) và cov
        'exy': so(EXY), 'exy_y': so(p11 + c), 'exy_tich': so(px1 * EY), 'exy_bo': so(p11),
        'cov': so(cov), 'cov_cong': so(EXY + px1 * EY), 'cov_nguoc': so(-cov), 'cov_bo': so(p11 - px1 * EY),
    }
