# Cỡ mẫu để độ dài khoảng tin cậy hai phía (2 eps) không vượt L.
from math import ceil
from bang import z, lam_tron


def tinh(bt):
    sg, dai, c = bt['sigma'], bt['dai'], bt['conf']
    a = round(1 - c, 4)
    za2, za = z(round(a / 2, 4)), z(a)
    eps = dai / 2
    ex = (za2 * sg / eps) ** 2
    return {
        'eps': lam_tron(eps),
        'za2': za2,
        'n_ct': lam_tron(ex),
        'n_min': ceil(ex - 1e-9),
        'sai_dai': ceil((za2 * sg / dai) ** 2 - 1e-9),      # lấy độ dài làm eps
        'sai_khong_bp': ceil(za2 * sg / eps - 1e-9),        # quên bình phương
        'sai_za': ceil((za * sg / eps) ** 2 - 1e-9),        # lỗi alpha-mot-phia-hai-phia
    }
