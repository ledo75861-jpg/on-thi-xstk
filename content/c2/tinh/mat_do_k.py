"""f(x) = k x^m trên [0; a]; tìm k."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    m, a = bt['m'], bt['a']
    return {'dung': so((m + 1) / a ** (m + 1)), 'sai_khong_tich': so(1 / a ** m), 'sai_quen_he_so': so(1 / a ** (m + 1)),
            'sai_mu': so((m + 1) / a ** m), 'sai_dao': so(a ** (m + 1) / (m + 1))}
