"""F bậc thang: F = F1 trên [1;2), F2 trên [2;3), F3 trên [3;4), 1 từ 4; tính P(2 <= X < 4)."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    F1, F2, F3 = bt['F1'], bt['F2'], bt['F3']
    return {'dung': so(F3 - F1), 'sai_hieu_F': so(1 - F2), 'sai_ca_hai': so(1 - F1),
            'sai_mo_hai': so(F3 - F2), 'sai_tong': so(F2 + F3 - F1) if F2 + F3 - F1 <= 1 else so(F3)}
