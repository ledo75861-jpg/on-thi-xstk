"""Bảng 2 x 3: X thuộc {0, 1}, Y thuộc {0, 1, 2}. pij là hàng X = i, cột Y = j."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    A = [[bt['p00'], bt['p01'], bt['p02']], [bt['p10'], bt['p11'], bt['p12']]]
    assert abs(sum(map(sum, A)) - 1) < 1e-9
    px = [sum(r) for r in A]
    py = [A[0][j] + A[1][j] for j in range(3)]
    EX = px[1]
    EY = py[1] + 2 * py[2]
    EXY = A[1][1] + 2 * A[1][2]
    VX = EX - EX * EX
    VY = py[1] + 4 * py[2] - EY * EY
    cov = EXY - EX * EY
    j = bt.get('j', 1)
    cond = A[1][j] / py[j]
    R = cov / (VX * VY) ** 0.5
    out = {
        'qj': so(py[j]), 'p1': so(px[1]), 'cond': so(cond), 'sai_dong_thoi': so(A[1][j]),
        'sai_dao': so(A[1][j] / px[1]), 'sai_le': so(px[1]), 'sai_tich': so(A[1][j] * py[j]),
        'EX': so(EX), 'EY': so(EY), 'EXY': so(EXY), 'cov': so(cov), 'sai_exy': so(EXY),
        'sai_cong': so(EXY + EX * EY), 'sai_tich_kv': so(EX * EY), 'sai_nguoc': so(EX * EY - EXY),
        'VX': so(VX), 'VY': so(VY), 'R': so(R), 'condE': so((A[1][j]) / py[j]),
    }
    return {k: v for k, v in out.items() if k in bt}
