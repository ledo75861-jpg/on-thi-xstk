# Cùng mẫu, tăng độ tin cậy từ c1 lên c2: độ dài khoảng gấp z2/z1 lần.
from bang import z, lam_tron


def tinh(bt):
    c1, c2 = bt['c1'], bt['c2']
    z1, z2 = z(round((1 - c1) / 2, 4)), z(round((1 - c2) / 2, 4))
    return {
        'z1': z1,
        'z2': z2,
        'ti_so': lam_tron(z2 / z1),
        'sai_nguoc': lam_tron(z1 / z2),                        # nghịch đảo
        'sai_bp': lam_tron((z2 / z1) ** 2),                    # bình phương
        'sai_conf': lam_tron(c2 / c1),                         # lấy tỷ số độ tin cậy
    }
