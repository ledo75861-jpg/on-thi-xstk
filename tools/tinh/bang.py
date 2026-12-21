"""Tra bảng cho script tính số của câu hỏi. Số lấy từ bang-tra/bang-tra.json (sinh từ config/bang-tra.yaml).

Quy ước làm tròn của đề (người dùng chốt 21/12/2026): phân vị lấy giá trị trong bảng (giá trị chính xác với z),
xét chữ số thập phân thứ ba rồi làm tròn 2 chữ số theo quy tắc thông thường, sau đó mới tính.

    from bang import z, phi, t, F, lam_tron

    z(0.05)         -> 1.64     z_α, P(Z > z_α) = α
    phi(1.23)       -> 0.8907   Φ(x) tra bảng (x làm tròn 2 chữ số; x âm dùng Φ(−x) = 1 − Φ(x))
    t(0.025, 15)    -> 2.13     t_α(ν) (bảng ghi 2.131)
    F(0.05, 3, 20)  -> 3.1      f_α(ν₁, ν₂)
    t(..., 'inf'), F(0.05, 'inf', 'inf'): dòng/cột ∞
    t_bang(0.025, 15) -> 2.131  giá trị đúng như bảng (chưa làm tròn), để ghi trong lời giải
    lam_tron(x)     -> x làm tròn 4 chữ số thập phân (quy định cho phương án)

Bậc tự do không có trong bảng thì báo lỗi: đề nên dùng bậc tự do có trong bảng.
"""
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

_B = json.loads((Path(__file__).resolve().parents[2] / 'bang-tra' / 'bang-tra.json').read_text(encoding='utf-8'))
_K = _B.get('lam_tron_phan_vi') or 2


def _tron(s, k=_K):
    return float(Decimal(str(s)).quantize(Decimal(1).scaleb(-k), ROUND_HALF_UP))


def lam_tron(x, k=4):
    """Làm tròn k chữ số thập phân theo quy tắc thông thường (5 thì làm tròn lên)."""
    return float(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-k), ROUND_HALF_UP))


def _a(alpha, ds, ten):
    if str(alpha) not in ds:
        raise ValueError(f'bảng {ten} không có α = {alpha} (có: {", ".join(ds)})')
    return ds.index(str(alpha))


def _n(n, ds, ten):
    if str(n) not in ds:
        raise ValueError(f'bảng {ten} không có bậc tự do {n}')
    return ds.index(str(n))


def z(alpha):
    pv = _B['z']['phan_vi']
    if str(alpha) not in pv:
        raise ValueError(f'chưa khai báo z_{alpha} trong config/bang-tra.yaml (z.phan_vi_alpha)')
    return float(pv[str(alpha)])


def phi(x):
    b = _B['z']
    am = x < 0
    s = f'{abs(x):.2f}'
    if s not in b['x']:
        raise ValueError(f'bảng chuẩn không có x = {s}')
    v = float(b['gia_tri'][b['x'].index(s)])
    if b['ham'] == 'laplace':
        return -v if am else v
    return lam_tron(1 - v, b['chu_so']) if am else v


def t_bang(alpha, n):
    b = _B['t']
    return b['gia_tri'][_n(n, b['n'], 'Student')][_a(alpha, b['alpha'], 'Student')]


def t(alpha, n):
    return _tron(t_bang(alpha, n))


def F_bang(alpha, n1, n2):
    b = _B['F']
    _a(alpha, b['alpha'], 'Fisher')
    return b['gia_tri'][str(alpha)][_n(n2, b['n2'], 'Fisher (ν₂)')][_n(n1, b['n1'], 'Fisher (ν₁)')]


def F(alpha, n1, n2):
    return _tron(F_bang(alpha, n1, n2))
