"""Phần dùng chung của các script tính số chương 7 (ANOVA một nhân tố).

Một biến thể cho số liệu các nhóm theo một trong bốn cách:
  d            : danh sách chuỗi số liệu thô "a; b; c", mỗi nhóm một chuỗi
  n, sx, sx2   : cỡ mẫu, tổng, tổng bình phương của từng nhóm
  n, xb, sh    : cỡ mẫu, trung bình, độ lệch chuẩn CHƯA hiệu chỉnh (chia n)
  n, xb, s     : cỡ mẫu, trung bình, độ lệch chuẩn đã hiệu chỉnh (chia n − 1)
`bang(bt)` in bảng số liệu của đề từ chính các số đó, nên số trên đề luôn khớp số đem tính.
"""
from math import sqrt

from bang import F, lam_tron, t, z  # noqa: F401  (tools/tinh/bang.py)


def so(x):
    return f'{x:g}'


def tach(s):
    return [float(x) for x in str(s).split(';')]


def nhom(bt):
    """(n, trung bình, SS trong nhóm) của từng nhóm."""
    if 'd' in bt:
        out = []
        for d in map(tach, bt['d']):
            xb = sum(d) / len(d)
            out.append((len(d), xb, sum((x - xb) ** 2 for x in d)))
        return out
    n = bt['n']
    if 'sx' in bt:
        return [(k, a / k, b - a * a / k) for k, a, b in zip(n, bt['sx'], bt['sx2'])]
    if 'sh' in bt:
        return [(k, x, k * s * s) for k, x, s in zip(n, bt['xb'], bt['sh'])]
    return [(k, x, (k - 1) * s * s) for k, x, s in zip(n, bt['xb'], bt['s'])]


class Anova:
    def __init__(self, bt):
        g = nhom(bt)
        self.n = [a for a, _, _ in g]
        self.xb = [b for _, b, _ in g]
        self.ssj = [c for _, _, c in g]
        self.k = len(g)
        self.N = sum(self.n)
        self.tb = sum(a * b for a, b in zip(self.n, self.xb)) / self.N
        self.ssb = sum(a * (b - self.tb) ** 2 for a, b in zip(self.n, self.xb))
        self.ssw = sum(self.ssj)
        self.sst = self.ssb + self.ssw
        self.d1 = self.k - 1
        self.d2 = self.N - self.k
        self.msb = self.ssb / self.d1
        self.msw = self.ssw / self.d2
        self.f = self.msb / self.msw

    def se_hieu(self, i, j):
        return sqrt(self.msw * (1 / self.n[i] + 1 / self.n[j]))


def bang(bt):
    ten = bt['ten']
    dau = '| ' + bt.get('cot', 'Nhóm') + ' | ' + ' | '.join(ten) + ' |'
    if 'd' in bt:
        dong = [f'| {bt.get("cot", "Nhóm")} | Số đo |', '|---|---|']
        dong += [f'| {a} | {b} |' for a, b in zip(ten, bt['d'])]
        return '\n'.join(dong)
    ke = '|---' * (len(ten) + 1) + '|'

    def hang(nhan, ds):
        return f'| {nhan} | ' + ' | '.join(so(x) for x in ds) + ' |'

    dong = [dau, ke, hang('Số quan sát', bt['n'])]
    if 'sx' in bt:
        dong += [hang('Tổng các giá trị', bt['sx']), hang('Tổng bình phương các giá trị', bt['sx2'])]
    else:
        dong.append(hang('Trung bình mẫu', bt['xb']))
        if 'sh' in bt:
            dong.append(hang('Độ lệch chuẩn mẫu chưa hiệu chỉnh (chia số quan sát)', bt['sh']))
        else:
            dong.append(hang('Độ lệch chuẩn mẫu đã hiệu chỉnh', bt['s']))
    return '\n'.join(dong)


def khoang(a, b):
    return f'({so(lam_tron(a))}; {so(lam_tron(b))})'
