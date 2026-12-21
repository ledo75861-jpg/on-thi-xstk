# Cỡ mẫu tối thiểu để ước lượng trung bình với độ chính xác eps cho trước (sigma đã biết).
from math import sqrt, ceil, floor
from bang import z, lam_tron


def tinh(bt):
    sg, eps, c = bt['sigma'], bt['eps'], bt['conf']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    ex = (za2 * sg / eps) ** 2
    return {
        'za2': za2,
        'za': za,
        'n_ct': lam_tron(ex),
        'n_min': ceil(ex - 1e-9),
        'sai_xuong': floor(ex),                            # làm tròn xuống
        'sai_khong_bp': ceil(za2 * sg / eps - 1e-9),       # quên bình phương
        'sai_za': ceil((za * sg / eps) ** 2 - 1e-9),       # lỗi alpha-mot-phia-hai-phia
        'sai_nua': ceil((za2 * sg / (2 * eps)) ** 2 - 1e-9),  # nhầm eps thành nửa
    }
