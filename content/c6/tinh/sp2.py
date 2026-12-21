# Script tính số chương 6. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng; phân vị tra bằng tools/tinh/bang.py.
from bang import lam_tron


def tinh(bt):
    n1, n2, s1, s2 = (bt[k] for k in ('n1', 'n2', 's1', 's2'))
    tu = (n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2
    return {
        'sp2': lam_tron(tu / (n1 + n2 - 2)),
        'sai_tb': lam_tron((s1 ** 2 + s2 ** 2) / 2),
        'sai_n': lam_tron((n1 * s1 ** 2 + n2 * s2 ** 2) / (n1 + n2)),
        'sai_bac': lam_tron(tu / (n1 + n2)),
        'sai_sd': lam_tron((((n1 - 1) * s1 + (n2 - 1) * s2) / (n1 + n2 - 2)) ** 2),
    }
