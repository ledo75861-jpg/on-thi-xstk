# Hàm dùng chung cho các bài gộp kiểm định (một mẫu và hai mẫu) để riêng cho thi thử.
from math import sqrt


def kl(bac_bo):
    return 'bác bỏ' if bac_bo else 'chưa bác bỏ'


def dau(tri, nguong):
    """Dấu so sánh đúng giữa hai số, để ghi trong lời giải."""
    return '>' if tri > nguong else '<'


def dac_trung(ds):
    """(trung bình, độ lệch chuẩn đã hiệu chỉnh, độ lệch chuẩn chưa hiệu chỉnh) của dữ liệu thô."""
    n = len(ds)
    xb = sum(ds) / n
    ss = sum((x - xb) ** 2 for x in ds)
    return xb, sqrt(ss / (n - 1)), sqrt(ss / n)


def liet_ke(ds):
    return '; '.join(f'{x:g}' for x in ds)
