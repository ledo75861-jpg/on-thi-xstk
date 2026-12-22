"""Ba nguồn, f là tỷ lệ không đạt; P(nguồn k | sản phẩm đạt)."""
from bang import lam_tron


def tinh(bt):
    p = [bt['p1'], bt['p2'], bt['p3']]
    f = [bt['f1'], bt['f2'], bt['f3']]
    k = bt['k'] - 1
    hong = sum(a * b for a, b in zip(p, f))
    tu = p[k] * (1 - f[k])
    return {
        'dat': lam_tron(1 - hong),
        'tu': lam_tron(tu),
        'dung': lam_tron(tu / (1 - hong)),
        'sai_tu': lam_tron(tu),                          # quên chia
        'sai_nham_bc': lam_tron(p[k] * f[k] / hong),     # điều kiện nhầm sang "không đạt"
        'sai_dao': lam_tron(1 - f[k]),                   # P(đạt | nguồn k)
        'sai_pk': lam_tron(p[k]),                        # bỏ qua thông tin
    }
