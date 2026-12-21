"""x, y chọn ngẫu nhiên trong [0; L]; P(x + y <= s) với s <= L bằng diện tích tam giác chia diện tích hình vuông."""
from bang import lam_tron


def tinh(bt):
    L, s = bt['L'], bt['s']
    return {
        'dung': lam_tron(s * s / (2 * L * L)),
        'sai_dai': lam_tron(s / L),                  # tỷ số độ dài thay diện tích
        'sai_vuong': lam_tron(s * s / (L * L)),      # diện tích hình vuông cạnh s, quên một nửa
        'sai_bu': lam_tron(1 - s * s / (2 * L * L)), # lấy phần bù
        'sai_nua': lam_tron(s / (2 * L)),
    }
