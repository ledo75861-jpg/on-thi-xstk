# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from bang import lam_tron


def tinh(bt):
    r = {}
    if 's1' in bt:
        ty = bt['s1'] / bt['s2']
        r['ty'] = lam_tron(ty)
        r['ty2'] = lam_tron(ty * ty)
        r['bac'] = bt['n1'] + bt['n2'] - 2
        r['bac_sai'] = bt['n1'] + bt['n2']
        r['bac_min'] = min(bt['n1'], bt['n2']) - 1
    elif 'm1' in bt:
        r['tong'] = bt['n1'] + bt['n2']
        r['fg'] = lam_tron((bt['m1'] + bt['m2']) / (bt['n1'] + bt['n2']))
    else:
        r['bac'] = bt['n'] - 1
        r['bac2'] = 2 * bt['n'] - 2
    return r
