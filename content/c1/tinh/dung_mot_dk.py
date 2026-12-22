"""P(đúng một trong A, B) khi biết P(A), P(B), P(B|A)."""
from bang import lam_tron


def tinh(bt):
    pa, pb, pba = bt['pa'], bt['pb'], bt['pba']
    pab = pa * pba
    return {
        'pab': lam_tron(pab),
        'dung': lam_tron(pa + pb - 2 * pab),
        'sai_hop': lam_tron(pa + pb - pab),                # ít nhất một
        'sai_doc_lap': lam_tron(pa + pb - 2 * pa * pb),    # coi như độc lập
        'sai_chi_a': lam_tron(pa - pab),                   # chỉ A xảy ra
        'sai_tong': lam_tron(pa + pb),                     # quên trừ phần giao
    }
