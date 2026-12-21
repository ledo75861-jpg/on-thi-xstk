# Script tính số cho một câu. Hàm tinh nhận một biến thể (dict), trả về các giá trị tính được, gồm cả giá trị
# của từng phương án sai (tính từ đúng lỗi đó). Script kiểm tra so từng giá trị với biến thể.
# Tra bảng bằng tools/tinh/bang.py: phân vị đã làm tròn 2 chữ số như quy ước của đề.
from math import sqrt
from bang import z, lam_tron


def tinh(bt):
    n, x, p0 = bt['n'], bt['x'], bt['p0']
    f = x / n
    return {
        'z': lam_tron((f - p0) / sqrt(p0 * (1 - p0) / n)),
        'sai_f': lam_tron((f - p0) / sqrt(f * (1 - f) / n)),   # lỗi f-thay-p0
    }
