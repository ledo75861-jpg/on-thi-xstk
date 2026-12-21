"""Sinh bảng tra chuẩn, Student, Fisher từ config/bang-tra.yaml vào bang-tra/bang-tra.json.

    python3 tools/bang-tra/tao.py            ghi lại file
    python3 tools/bang-tra/tao.py --kiem     so với file đang có và với các giá trị `doi_chieu` (CI)

Cần scipy, pyyaml. Số làm tròn đúng số chữ số như bảng gốc, lưu dạng chuỗi để giữ số 0 cuối (vd "3.10").
Bậc tự do "inf" là dòng/cột ∞ của bảng.
"""
import json, math, sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import yaml
from scipy import stats

GOC = Path(__file__).resolve().parents[2]
CFG = GOC / 'config' / 'bang-tra.yaml'
RA = GOC / 'bang-tra' / 'bang-tra.json'


def so(n):
    return math.inf if str(n) == 'inf' else n


def dinh_dang(x, b):
    k = b['chu_so'] if abs(x) < 100 else b.get('chu_so_tu_100', b['chu_so'])
    return f'{x:.{k}f}'


def t_isf(a, n):
    return stats.norm.isf(a) if so(n) == math.inf else stats.t.isf(a, n)


def f_isf(a, n1, n2):
    n1, n2 = so(n1), so(n2)
    if n1 == math.inf and n2 == math.inf:
        return 1.0
    if n2 == math.inf:  # F(ν₁, ∞) = χ²(ν₁)/ν₁
        return stats.chi2.isf(a, n1) / n1
    if n1 == math.inf:  # F(∞, ν₂) = ν₂/χ²(ν₂) tại mức 1 − α
        return n2 / stats.chi2.ppf(a, n2)
    return stats.f.isf(a, n1, n2)


def tao(cfg):
    z = cfg['z']
    n = round((z['x_den'] - z['x_tu']) / z['buoc'])
    xs = [round(z['x_tu'] + i * z['buoc'], 10) for i in range(n + 1)]
    ham = (lambda x: stats.norm.cdf(x)) if z['ham'] == 'cdf' else (lambda x: stats.norm.cdf(x) - 0.5)
    # z_α: giá trị chính xác, xét chữ số thập phân thứ 3 rồi làm tròn 2 chữ số (1.6449 -> 1.64; quy định thi 5.1).
    phan_vi = {str(a): str(Decimal(repr(float(stats.norm.isf(a)))).quantize(Decimal('0.01'), ROUND_HALF_UP)) for a in z.get('phan_vi_alpha', [])}
    t, F = cfg['t'], cfg['F']
    return {
        'da_doi_chieu': bool(cfg.get('da_doi_chieu')),
        'nguon': cfg.get('nguon') or '',
        'lam_tron_phan_vi': cfg.get('lam_tron_phan_vi'),
        'z': {'ten': z['ten'], 'ham': z['ham'], 'chu_so': z['chu_so'], 'buoc': z['buoc'],
              'x': [f'{x:.2f}' for x in xs], 'gia_tri': [f'{ham(x):.{z["chu_so"]}f}' for x in xs], 'phan_vi': phan_vi},
        't': {'ten': t['ten'], 'alpha': [str(a) for a in t['alpha']], 'n': [str(n) for n in t['bac_tu_do']],
              'gia_tri': [[dinh_dang(t_isf(a, n), t) for a in t['alpha']] for n in t['bac_tu_do']]},
        'F': {'ten': F['ten'], 'alpha': [str(a) for a in F['alpha']], 'n1': [str(n) for n in F['n1']], 'n2': [str(n) for n in F['n2']],
              'gia_tri': {str(a): [[dinh_dang(f_isf(a, n1, n2), F) for n1 in F['n1']] for n2 in F['n2']] for a in F['alpha']}},
    }


def tra(b, d):
    if d['bang'] == 't':
        return b['t']['gia_tri'][b['t']['n'].index(str(d['n']))][b['t']['alpha'].index(str(d['alpha']))]
    if d['bang'] == 'F':
        F = b['F']
        return F['gia_tri'][str(d['alpha'])][F['n2'].index(str(d['n2']))][F['n1'].index(str(d['n1']))]
    if d['bang'] == 'z':
        return b['z']['gia_tri'][b['z']['x'].index(f'{d["x"]:.2f}')]
    raise ValueError(d['bang'])


def main():
    cfg = yaml.safe_load(CFG.read_text(encoding='utf-8'))
    b = tao(cfg)
    moi = json.dumps(b, ensure_ascii=False, separators=(',', ':')) + '\n'
    loi = 0
    for d in cfg.get('doi_chieu') or []:
        try:
            v = tra(b, d)
        except (ValueError, KeyError) as e:
            print(f'✗ config/bang-tra.yaml > doi_chieu {d}: không tra được ({e})')
            loi += 1
            continue
        if v != str(d['gia_tri']):
            print(f'✗ bảng {d["bang"]} {d}: bảng sinh ra {v}, bảng gốc {d["gia_tri"]} ({d.get("nguon", "")})')
            loi += 1
    if '--kiem' in sys.argv:
        cu = RA.read_text(encoding='utf-8') if RA.exists() else ''
        if cu != moi:
            print('✗ bang-tra/bang-tra.json chưa khớp config/bang-tra.yaml: chạy "npm run bang-tra" rồi commit lại')
            loi += 1
        sys.exit(1 if loi else 0)
    if loi:
        sys.exit(1)
    RA.parent.mkdir(exist_ok=True)
    RA.write_text(moi, encoding='utf-8')
    print(f'Đã ghi {RA.relative_to(GOC)}')


if __name__ == '__main__':
    main()
