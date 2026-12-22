"""(A nối tiếp B) song song với C; P(hệ thống hoạt động)."""
from bang import lam_tron


def tinh(bt):
    p1, p2, p3 = bt['p1'], bt['p2'], bt['p3']
    return {
        'dung': lam_tron(1 - (1 - p1 * p2) * (1 - p3)),
        'sai_noi_tiep': lam_tron(p1 * p2 * p3),                          # coi cả ba nối tiếp
        'sai_song_song': lam_tron(1 - (1 - p1) * (1 - p2) * (1 - p3)),   # coi cả ba song song
        'sai_dao': lam_tron((1 - (1 - p1) * (1 - p2)) * p3),             # đảo nối tiếp với song song
        'sai_hong': lam_tron((1 - p1 * p2) * (1 - p3)),                  # xác suất hệ thống hỏng
    }
