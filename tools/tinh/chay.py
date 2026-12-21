"""Chạy lại script tính số của mọi câu và bài gộp cho mọi biến thể.

Script (content/cX/tinh/<tên>.py hoặc content/bai-gop/tinh/<tên>.py) có hàm tinh(bt) nhận một biến thể (dict)
và trả về dict các giá trị tính được, gồm cả giá trị của các phương án sai (tính từ đúng lỗi đó).
Mỗi giá trị trả về phải bằng giá trị cùng tên ghi trong biến thể. Script tra bảng bằng tools/tinh/bang.py.

Vào (stdin): JSON [{"noi": ..., "script": ..., "bien_the": [...]}, ...]
Ra (stdout): JSON {"loi": [{"noi", "loi"}], "tinh": {noi: [các tên script tính ra]}}
"""
import json, runpy, sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))


def bang(a, b):
    so = (int, float, Fraction)
    if isinstance(a, so) and not isinstance(a, bool) and isinstance(b, so) and not isinstance(b, bool):
        return abs(Fraction(a) - Fraction(b)) < Fraction(1, 10**9)
    return str(a).strip() == str(b).strip()


def main():
    viec = json.load(sys.stdin)
    loi = []
    tinh = {}
    for v in viec:
        try:
            ham = runpy.run_path(v['script'])['tinh']
        except Exception as e:  # noqa: BLE001
            loi.append({'noi': v['noi'], 'loi': f'không chạy được script {v["script"]}: {e}'})
            continue
        ten = set()
        for i, bt in enumerate(v['bien_the']):
            try:
                kq = ham(dict(bt))
            except Exception as e:  # noqa: BLE001
                loi.append({'noi': v['noi'], 'loi': f'bien_the[{i}]: script lỗi: {e!r}'})
                continue
            if not isinstance(kq, dict) or not kq:
                loi.append({'noi': v['noi'], 'loi': f'bien_the[{i}]: hàm tinh phải trả về dict các giá trị tính được'})
                continue
            ten |= set(kq)
            for k, x in kq.items():
                if k not in bt:
                    loi.append({'noi': v['noi'], 'loi': f'bien_the[{i}]: script tính "{k}" = {x} nhưng biến thể không ghi "{k}"'})
                elif not bang(x, bt[k]):
                    loi.append({'noi': v['noi'], 'loi': f'bien_the[{i}]: biến thể ghi {k} = {bt[k]}, script tính ra {x}'})
        tinh[v['noi']] = sorted(ten)
    json.dump({'loi': loi, 'tinh': tinh}, sys.stdout, ensure_ascii=False)


if __name__ == '__main__':
    main()
