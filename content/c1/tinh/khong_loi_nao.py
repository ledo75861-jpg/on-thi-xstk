"""P(không xảy ra biến cố nào) khi biết P(A), P(B), P(B|A)."""
from bang import lam_tron


def tinh(bt):
    pa, pb, pba = bt['pa'], bt['pb'], bt['pba']
    pab = pa * pba
    return {
        'pab': lam_tron(pab),
        'hop': lam_tron(pa + pb - pab),
        'dung': lam_tron(1 - (pa + pb - pab)),
        'sai_hop': lam_tron(pa + pb - pab),            # xác suất có ít nhất một
        'sai_quen_giao': lam_tron(1 - pa - pb),        # quên cộng lại P(AB)
        'sai_doc_lap': lam_tron((1 - pa) * (1 - pb)),  # coi như độc lập
        'sai_khong_ca_hai': lam_tron(1 - pab),         # phần bù của "cả hai"
    }
