# Script tính số chương 8. Phương án sai tính từ đúng lỗi ghi ở khóa tương ứng.
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from hoiquy import *  # noqa: E402,F403


def tinh(bt):
    n, sst, f = bt['n'], bt['sst'], bt['f_qs']
    nu = n - 2
    sse = sst / (1 + f / nu)
    return {
        'kq': lam_tron(sse),
        'ssr': lam_tron(sst - sse),
        'sai_nhan': lam_tron(sst / (1 + f)),
        'sai_n1': lam_tron(sst / (1 + f / (n - 1))),
        'sai_chia': lam_tron(sst / f),
        'r2': lam_tron(f / (f + nu)),
    }
