"""m lần xét nghiệm độc lập đều dương tính: P(bệnh | m lần dương)."""
from bang import lam_tron


def tinh(bt):
    pb, se, fp, m = bt['pb'], bt['se'], bt['fp'], bt['m']
    mot = pb * se / (pb * se + (1 - pb) * fp)
    tu = pb * se ** m
    return {
        'dung': lam_tron(tu / (tu + (1 - pb) * fp ** m)),
        'mot': lam_tron(mot),                              # chỉ một lần dương
        'sai_binh': lam_tron(mot ** m),                    # lũy thừa m của xác suất một lần
        'sai_tu': lam_tron(tu),                            # chưa chia P(m lần dương)
        'sai_cong': lam_tron(m * mot),                     # cộng dồn m lần
    }
