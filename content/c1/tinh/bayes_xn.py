"""Xét nghiệm: tỷ lệ mắc pb, độ nhạy se, dương tính giả fp; P(bệnh | dương)."""
from bang import lam_tron


def tinh(bt):
    pb, se, fp = bt['pb'], bt['se'], bt['fp']
    pd = pb * se + (1 - pb) * fp
    return {
        'pd': lam_tron(pd),
        'dung': lam_tron(pb * se / pd),
        'sai_se': lam_tron(se),                  # P(dương | bệnh) thay P(bệnh | dương)
        'sai_tu': lam_tron(pb * se),             # chưa chia P(dương)
        'sai_1_fp': lam_tron(1 - fp),            # độ đặc hiệu
        'sai_pd': lam_tron(pd),                  # P(dương) thay P(bệnh | dương)
    }
