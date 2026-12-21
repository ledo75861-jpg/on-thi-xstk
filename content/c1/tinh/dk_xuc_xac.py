"""Hai xúc xắc: A tổng bằng s, B có ít nhất một mặt k."""
from bang import lam_tron


def tinh(bt):
    s, k = bt['s'], bt['k']
    cap = [(a, b) for a in range(1, 7) for b in range(1, 7)]
    A = [c for c in cap if sum(c) == s]
    B = [c for c in cap if k in c]
    AB = [c for c in A if k in c]
    return {
        'nA': len(A), 'nB': len(B), 'nAB': len(AB),
        'dung': lam_tron(len(AB) / len(B)),
        'sai_giao': lam_tron(len(AB) / 36),           # P(AB), mẫu là cả 36 cặp
        'sai_pa': lam_tron(len(A) / 36),              # P(A), bỏ điều kiện
        'sai_dao': lam_tron(len(AB) / len(A)),        # P(B|A)
        'sai_pb': lam_tron(len(B) / 36),              # P(B)
    }
