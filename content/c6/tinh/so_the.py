"""Tính lại mọi con số trên thẻ chương 6 (chạy: python3 content/c6/tinh/so_the.py)."""
import sys
from math import sqrt
from pathlib import Path
from statistics import mean, variance

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'tools' / 'tinh'))
from bang import z, t


def bang(x, y):
    assert round(x, 4) == y, (x, y)


# Ví dụ xuyên suốt: 36 gói máy A (501 g), 64 gói máy B (499 g), s = 4.8 g.
se = sqrt(4.8**2 / 36 + 4.8**2 / 64)
bang(4.8**2 / 36, 0.64); bang(4.8**2 / 64, 0.36); bang(se, 1)
bang((501 - 499) / se, 2)
assert (z(0.05), z(0.025)) == (1.64, 1.96)

# Gộp phương sai: 10 và 8 gói.
sp2 = (9 * 3**2 + 7 * 4**2) / 16
bang(sp2, 12.0625)
se_g = sqrt(sp2 * (1 / 10 + 1 / 8))
bang((503 - 499) / se_g, 2.4280)
assert t(0.05, 16) == 1.75
bang(3 / 4, 0.75)

# Không gộp: 10 và 15 gói.
a, b = 2**2 / 10, 6**2 / 15
bang(a, 0.4); bang(b, 2.4); bang(4 / sqrt(a + b), 2.3905)
assert round((a + b)**2 / (a**2 / 9 + b**2 / 14), 2) == 18.27
assert round(2 / 6, 2) == 0.33
assert t(0.05, 18) == 1.73 and t(0.025, 18) == 2.10 and t(0.025, 23) == 2.07
sp2 = (9 * 4 + 14 * 36) / 23
bang(sp2, 23.4783); bang(4 / sqrt(sp2 * (1 / 10 + 1 / 15)), 2.0221)

# Quên chia n.
bang(sqrt(4.8**2 + 4.8**2), 6.7882); bang(2 / sqrt(2 * 4.8**2), 0.2946)

# Theo cặp.
truoc, sau = [52, 61, 45, 70, 58], [49, 57, 44, 65, 56]
d = [x - y for x, y in zip(truoc, sau)]
assert d == [3, 4, 1, 5, 2] and mean(d) == 3 and variance(d) == 2.5
bang(3 / sqrt(2.5 / 5), 4.2426); assert t(0.05, 4) == 2.13
bang(variance(truoc), 88.7); bang(variance(sau), 64.7)
se_dl = sqrt((88.7 + 64.7) / 5)
bang(se_dl, 5.5390); bang(3 / se_dl, 0.5416)

# Hai tỷ lệ.
f = (20 + 36) / 400
bang(f, 0.14); bang(0.08 / sqrt(f * (1 - f) * (1 / 100 + 1 / 300)), 1.9967)
bang(0.08 / sqrt(0.2 * 0.8 / 100 + 0.12 * 0.88 / 300), 1.8107)

# Khoảng tin cậy.
assert (round(2 - 1.96, 2), round(2 + 1.96, 2), round(2 - 1.64, 2), round(2 + 1.64, 2)) == (0.04, 3.96, 0.36, 3.64)
eps = 1.96 * sqrt(0.15 * 0.85 / 200 + 0.08 * 0.92 / 300)
bang(eps, 0.0582); bang(0.07 - eps, 0.0118); bang(0.07 + eps, 0.1282)
# Khoảng tin cậy theo cặp.
assert t(0.025, 4) == 2.78
eps = 2.78 * sqrt(2.5 / 5)
bang(eps, 1.9658); bang(3 - eps, 1.0342); bang(3 + eps, 4.9658)
print('Số trên thẻ chương 6: khớp.')
