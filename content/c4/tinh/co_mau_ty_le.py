# Cỡ mẫu tối thiểu ước lượng tỷ lệ khi chưa có thông tin về p (quy ước n >= (z/(2 eps))^2).
from math import ceil
from bang import z, lam_tron


def tinh(bt):
    eps, c = bt['eps'], bt['conf']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    ex = (za2 / (2 * eps)) ** 2
    return {
        'za2': za2,
        'za': za,
        'n_ct': lam_tron(ex),
        'n_min': ceil(ex - 1e-9),
        'sai_khong_2': ceil((za2 / eps) ** 2 - 1e-9),       # quên hệ số 2 ở mẫu
        'sai_za': ceil((za / (2 * eps)) ** 2 - 1e-9),       # lỗi alpha-mot-phia-hai-phia
        'sai_khong_bp': ceil(za2 / (2 * eps) - 1e-9),       # quên bình phương
    }
