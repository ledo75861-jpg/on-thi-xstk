"""Bảng X = 1..5: trung vị là giá trị đầu tiên có F >= 0.5."""
from bang import lam_tron


def so(x):
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def tinh(bt):
    p = [bt['p1'], bt['p2'], bt['p3'], bt['p4'], bt['p5']]
    F, md = 0, None
    for i, q in enumerate(p, 1):
        F += q
        if md is None and F >= 0.5 - 1e-9:
            assert abs(F - 0.5) > 1e-9, 'trung vị không duy nhất'
            md = i
    E = sum(i * q for i, q in enumerate(p, 1))
    return {'md': md, 'mod': p.index(max(p)) + 1, 'E': so(E), 'Fmd': so(sum(p[:md]))}
