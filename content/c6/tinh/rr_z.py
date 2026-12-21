# Miền bác bỏ hai phía của kiểm định hai tỷ lệ.
from bang import z


def tinh(bt):
    a = bt['alpha']
    return {'z2': z(round(a / 2, 4)), 'z1': z(a)}
