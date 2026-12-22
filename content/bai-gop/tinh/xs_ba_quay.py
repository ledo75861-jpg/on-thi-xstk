# Bài gộp ba quầy phục vụ: thời gian đều, mũ, chuẩn.
# Phương án sai tính từ đúng lỗi ghi trong bài; bảng chuẩn tra bằng tools/tinh/bang.py.
from math import comb, exp, factorial, sqrt
from bang import lam_tron, phi


def so(x):
    if isinstance(x, str):
        return x
    x = lam_tron(x)
    return int(x) if x == int(x) else x


def Phi(z):
    """Tra bảng; z phải đúng 2 chữ số để người giải không phải làm tròn giữa chừng."""
    assert abs(z - round(z, 2)) < 1e-9, z
    return phi(round(z, 2))


def tra(z):
    """Tra bảng cho phương án sai: người làm sai làm tròn z 2 chữ số rồi tra."""
    return phi(round(z, 2))

def tinh(bt):
    pa, pb, pc = bt['pa'] / 100, bt['pb'] / 100, bt['pc'] / 100
    lo, hi, m, mu, sd, t, n = (bt[k] for k in ('lo', 'hi', 'm', 'mu', 'sd', 't', 'n'))
    w = (pa, pb, pc)
    z = (t - mu) / sd
    S = ((hi - t) / (hi - lo), exp(-t / m), 1 - Phi(z))
    p = sum(a * b for a, b in zip(w, S))
    it2 = lambda p: 1 - (1 - p) ** n - n * p * (1 - p) ** (n - 1)
    kq = dict(
        wa=pa, wb=pb, wc=pc, z=z, SA=S[0], SB=S[1], SC=S[2],
        d2=p, s2a=pa * (1 - S[0]) + pb * S[1] + pc * S[2], s2b=sum(S) / 3, s2c=1 - p,
        d3=pa * S[0] / p, s3a=S[0], s3b=pa, s3c=pa * S[0],
        d4=it2(p), s4a=comb(n, 2) * p ** 2 * (1 - p) ** (n - 2), s4b=sum(a * it2(b) for a, b in zip(w, S)), s4c=1 - (1 - p) ** n, s4d=p ** 2,
    )
    return {k: so(v) for k, v in kq.items()}
