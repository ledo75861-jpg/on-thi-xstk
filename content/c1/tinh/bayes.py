"""Bayes ba nhóm: P(H_k | F) với k = bt['k'] (1..3)."""
from bang import lam_tron


def tinh(bt):
    p = [bt['p1'], bt['p2'], bt['p3']]
    f = [bt['f1'], bt['f2'], bt['f3']]
    k = bt['k'] - 1
    tp = sum(a * b for a, b in zip(p, f))
    tu = p[k] * f[k]
    return {
        'pF': lam_tron(tp),
        'dung': lam_tron(tu / tp),
        'sai_tu': lam_tron(tu),                          # tử số, quên chia P(F)
        'sai_dao': lam_tron(f[k]),                       # P(F|H_k) thay P(H_k|F)
        'sai_tb': lam_tron(tu / (sum(f) / 3)),           # chia cho trung bình các tỷ lệ
        'sai_pk': lam_tron(p[k]),                        # cho rằng biết F không đổi gì
    }
