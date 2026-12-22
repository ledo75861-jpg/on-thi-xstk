# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


# Cặp nhóm nào khác nhau theo Fisher LSD. Mỗi cặp có LSD riêng vì cỡ mẫu khác nhau.
CAP = [(0, 1), (0, 2), (1, 2)]


def ten_tap(tap):
    if not tap:
        return 'Không có cặp nào khác nhau'
    if len(tap) == 3:
        return 'Cả ba cặp đều khác nhau'
    ds = [f'({i + 1}; {j + 1})' for i, j in CAP if (i, j) in tap]
    return 'Chỉ một cặp là cặp ' + ds[0] if len(ds) == 1 else 'Hai cặp ' + ' và '.join(ds)


def tinh(bt):
    a = Anova(bt)
    assert a.k == 3
    assert a.f > F(0.05, a.d1, a.d2) + 0.1, f'đề nói F đã bác bỏ nhưng F = {a.f}'
    q = t(0.025, a.d2)
    hieu = {c: abs(a.xb[c[0]] - a.xb[c[1]]) for c in CAP}
    lsd = {c: q * a.se_hieu(*c) for c in CAP}
    for c in CAP:
        assert abs(hieu[c] - lsd[c]) > 0.03 * lsd[c], f'cặp {c} quá sát LSD: {hieu[c]} và {lsd[c]}'
    dung = frozenset(c for c in CAP if hieu[c] > lsd[c])
    # Lỗi 1: tính một LSD cho cặp (1; 2) rồi dùng cho cả ba cặp. Lỗi 2: quên căn.
    mot = frozenset(c for c in CAP if hieu[c] > lsd[(0, 1)])
    can = frozenset(c for c in CAP if hieu[c] > q * a.msw * (1 / a.n[c[0]] + 1 / a.n[c[1]]))
    khac = []
    du = [frozenset(x) for x in ([], CAP, [CAP[0]], [CAP[1]], [CAP[2]], CAP[:2], CAP[1:], [CAP[0], CAP[2]])]
    du.sort(key=lambda s: len(s ^ dung))  # ưu tiên tập gần đáp án đúng
    for s in [mot, can] + du:
        if s != dung and s not in khac:
            khac.append(s)
    out = {'bang': bang(bt), 'msw': lam_tron(a.msw), 'd2': a.d2, 't': q, 'dung': ten_tap(dung)}
    for m, s in enumerate(khac[:4], 1):
        out[f'sai{m}'] = ten_tap(s)
    for c in CAP:
        ma = f'{c[0] + 1}{c[1] + 1}'
        out['h' + ma] = lam_tron(hieu[c])
        out['l' + ma] = lam_tron(lsd[c])
    return out
