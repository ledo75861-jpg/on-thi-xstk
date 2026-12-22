# Script tính số chương 7. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from anova import *  # noqa: E402,F403


# Kết luận kiểm định F. Phương án nào cũng ghi bất đẳng thức đúng với số của nó.
def cau(f, c):
    if f > c:
        return f'Bác bỏ $H_0$, vì $F \\approx {so(f)} > {so(c)}$'
    return f'Chưa bác bỏ $H_0$, vì $F \\approx {so(f)} < {so(c)}$'


def tinh(bt):
    a = Anova(bt)
    c = F(0.05, a.d1, a.d2)
    f = lam_tron(a.f)
    assert abs(f - c) >= 0.05, f'F = {f} quá sát ngưỡng {c}'
    bac = f > c
    nguoc = (f'Chưa bác bỏ $H_0$, vì $F \\approx {so(f)} > {so(c)}$' if bac
             else f'Bác bỏ $H_0$, vì $F \\approx {so(f)} < {so(c)}$')
    qua = (f'Bác bỏ $H_0$: {a.k} trung bình đôi một khác nhau, vì $F > {so(c)}$' if bac
           else f'Chấp nhận chắc chắn {a.k} trung bình bằng nhau, vì $F < {so(c)}$')
    g = lam_tron(a.ssb / a.ssw)          # quên chia bậc tự do
    c2 = F(0.05, a.k, a.d2)              # dùng k thay k − 1 ở bậc tự do tử
    assert c2 != c and abs(g - f) > 0.01 * f
    return {
        'bang': bang(bt),
        'k': a.k,
        'd1': a.d1,
        'd2': a.d2,
        'ssb': lam_tron(a.ssb),
        'ssw': lam_tron(a.ssw),
        'f': f,
        'c': c,
        'kl': cau(f, c),
        'nguoc': nguoc,
        'qua': qua,
        'sai_ss': cau(g, c),
        'sai_bac': cau(f, c2),
    }
