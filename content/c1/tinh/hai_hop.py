"""Chuyển một chip từ khay I (a đạt, b lỗi) sang khay II (c đạt, d lỗi), rồi lấy một chip từ khay II."""
from bang import lam_tron


def tinh(bt):
    a, b, c, d = bt['a'], bt['b'], bt['c'], bt['d']
    pl, pt = b / (a + b), a / (a + b)
    nl, nt = (d + 1) / (c + d + 1), d / (c + d + 1)
    P = pl * nl + pt * nt
    return {
        'dung': lam_tron(P),
        'sai_khong_chuyen': lam_tron(d / (c + d)),                        # bỏ qua bước chuyển
        'sai_gop': lam_tron((b + d) / (a + b + c + d)),                   # đổ chung hai khay
        'sai_khong_tang': lam_tron(pl * (d + 1) / (c + d) + pt * d / (c + d)),  # quên khay II tăng thêm một chip
        'sai_mot_nhanh': lam_tron(pl * nl),                               # chỉ tính nhánh chuyển chip lỗi
        'nguoc': lam_tron(pl * nl / P),
        'ng_pk': lam_tron(pl),                                            # bỏ qua thông tin
        'ng_dao': lam_tron(nl),                                           # P(F | H) thay P(H | F)
        'ng_tu': lam_tron(pl * nl),                                       # quên chia P(F)
        'ng_bu': lam_tron(pt * nt / P),                                   # nhánh chip đạt
    }
