# Hàm dùng chung cho các bài gộp kiểm định phần luyện tập.
from math import sqrt


def kl(bac_bo):
    return 'bác bỏ' if bac_bo else 'chưa bác bỏ'


def so_sanh(tri, nguong):
    """Dấu so sánh đúng giữa hai số, để ghi trong lời giải."""
    return '>' if tri > nguong else '<'


def mau_tho(ds):
    """(trung bình, độ lệch chuẩn đã hiệu chỉnh) của dữ liệu thô."""
    n = len(ds)
    xb = sum(ds) / n
    return xb, sqrt(sum((x - xb) ** 2 for x in ds) / (n - 1))
