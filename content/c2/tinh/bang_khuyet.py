"""X thuộc {1, 2}, Y thuộc {0, 1, 2}, hai ô a, b khuyết; biết E(Y) thì tìm được a, b rồi tính E(XY)."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    p10, p11, p21, p22, EY = bt['p10'], bt['p11'], bt['p21'], bt['p22'], bt['EY']
    # a = P(X=1, Y=2), b = P(X=2, Y=0)
    a = (EY - p11 - p21 - 2 * p22) / 2
    b = 1 - p10 - p11 - p21 - p22 - a
    assert a > 0 and b > 0
    EXY = p11 + 2 * a + 2 * p21 + 4 * p22
    EX = p10 + p11 + a + 2 * (b + p21 + p22)
    return {'a': so(a), 'dung': so(EXY), 'sai_tich': so(EX * EY), 'sai_khuyet': so(EXY - 2 * a),
            'sai_hoan': so(p11 + 2 * b + 2 * p21 + 4 * p22), 'sai_x': so(p11 + 2 * a + p21 + 2 * p22)}
