# Bài gộp kho linh kiện ba nguồn: đều, mũ, chuẩn.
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
    L, m, mu, vv, t, t1, t2, n = (bt[k] for k in ('L', 'm', 'mu', 'vv', 't', 't1', 't2', 'n'))
    sd = sqrt(vv)
    w = (pa, pb, pc)
    F = lambda x: (min(x / L, 1), 1 - exp(-x / m), Phi((x - mu) / sd))
    S = lambda x: [1 - f for f in F(x)]
    T = lambda ds: sum(a * b for a, b in zip(w, ds))
    Ft = F(t)
    p = T(Ft)
    S1, S2 = T(S(t1)), T(S(t2))
    mot = [1 - (1 - f) ** n for f in Ft]
    kq = dict(
        sd=sd, zt=(t - mu) / sd, FA=Ft[0], FB=Ft[1], FC=Ft[2],
        d1=p, s1a=pa * Ft[0] + pb * exp(-t / m) + pc * Ft[2], s1b=sum(Ft) / 3,
        s1c=pa * Ft[0] + pb * Ft[1] + pc * tra((t - mu) / vv),
        d2=pb * Ft[1] / p, s2b=pb, s2c=pb * Ft[1], s2d=pa * Ft[0] / p,
        S1=S1, S2=S2, d3=S2 / S1, s3a=T(S(t2 - t1)), s3c=T([b / a for a, b in zip(S(t1), S(t2))]),
        d4=T(mot), s4a=1 - (1 - p) ** n, s4b=sum(mot) / 3, s4c=T([n * f * (1 - f) ** (n - 1) for f in Ft]),
        GA=mot[0], GB=mot[1], GC=mot[2],
    )
    return {k: so(v) for k, v in kq.items()}
