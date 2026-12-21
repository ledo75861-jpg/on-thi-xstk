"""P(A + B) = P(A) + P(B) - P(AB) và các biến thể."""
from bang import lam_tron


def tinh(bt):
    pa, pb, pab = bt['pa'], bt['pb'], bt['pab']
    return {
        'pab': pab,
        'dung': lam_tron(pa + pb - pab),
        'sai_quen_giao': lam_tron(pa + pb),                  # quên trừ P(AB)
        'sai_nhan': lam_tron(pa * pb),                       # nhân thay cộng
        'sai_tru_hai': lam_tron(pa + pb - 2 * pab),          # trừ hai lần (đúng một trong hai)
        'sai_doc_lap': lam_tron(pa + pb - pa * pb),          # trừ P(A)P(B) dù chưa biết độc lập
        'dung_mot': lam_tron(pa + pb - 2 * pab),
        'sai_khong_co': lam_tron(1 - pa - pb + pab),         # xác suất không biến cố nào xảy ra
    }
