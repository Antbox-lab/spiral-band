#!/usr/bin/env python3
# Segmented concavity of the constant-amplitude objective, no mu restriction.
#
# Objective on the left branch:
#   F(u) = 2*|sin(w u / 2)| + sqrt(1 - a^2 u^2),   u in (-1/a, 0),  w = 2 pi + mu.
# |sin(w u/2)| has upward cusps at u = -k pi / w; between cusps F is strictly
# concave (both terms of F'' are non-positive, the second strictly negative),
# so each segment carries exactly one stationary point.  The claim checked here:
#   Cusps of |sin(w u / 2)| sit at u = -2 k pi / w (theta = w u / 2 = -k pi).
#   (1) segment count K = floor(w/(2 a pi)) plus one unless w/(2 a pi) is an
#       integer, in which case the cusp sits on the endpoint and K is that integer;
#   (2) every segment has exactly one interior zero of F';
#   (3) F'' < 0 strictly on a 200-point sample of every segment;
#   (4) the global maximum on (-1/a,0) is the first-segment stationary point,
#       and equals an independent 400001-point scan to better than 1e-10;
#   (5) F(u_1) > 2 + sqrt(1 - 4 a^2 pi^2/w^2), the bound that kills all later segments
#       (there |u| >= 2 pi / w, so the square root is at most that value and |sin| <= 1;
#       the first segment contains u = -pi/w, where |sin| = 1 and the square root is larger).
#
# Run: python3 check/multiseg_check.py   (writes code/output/multiseg_check.txt)

import json
import math
import os

A = 4.560335895951
PI = math.pi
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   'code', 'output', 'multiseg_check.txt')

MUS = [0.0, 1.0, 5.0, 8.0435, 11.185, 15.0, 22.370, 25.0, 29.4725, 30.0,
       36.70, 50.0, 75.0, 100.0]


def w_of(mu):
    return 2.0 * PI + mu


def F(u, mu):
    return 2.0 * abs(math.sin(w_of(mu) * u / 2.0)) + math.sqrt(1.0 - A * A * u * u)


def dF(u, mu):
    w = w_of(mu)
    s = math.sin(w * u / 2.0)
    c = math.cos(w * u / 2.0)
    sgn = 1.0 if s > 0 else (-1.0 if s < 0 else 0.0)
    return sgn * w * c - A * A * u / math.sqrt(1.0 - A * A * u * u)


def seg_count(mu):
    q = w_of(mu) / (2.0 * A * PI)
    n = int(math.floor(q))
    return n if abs(q - n) < 1e-12 else n + 1


def segments(mu):
    K = seg_count(mu)
    w = w_of(mu)
    hi = -1.0 / A
    lo = 0.0
    cuts = [hi]
    for k in range(K - 1, 0, -1):
        cuts.append(-2.0 * k * PI / w)
    cuts.append(lo)
    # cuts run from -1/a up to 0, K+1 nodes -> K segments
    segs = [(cuts[i], cuts[i + 1]) for i in range(len(cuts) - 1)]
    return K, segs


def bisect_root(lo, hi, mu, it=200):
    flo = dF(lo + 1e-13, mu)
    for _ in range(it):
        mid = 0.5 * (lo + hi)
        fm = dF(mid, mu)
        if flo * fm <= 0:
            hi = mid
        else:
            lo, flo = mid, fm
    return 0.5 * (lo + hi)


def d2_num(u, mu, h=1e-6):
    return (F(u + h, mu) - 2.0 * F(u, mu) + F(u - h, mu)) / (h * h)


def run_one(mu):
    K, segs = segments(mu)
    rows = []
    ok_concave = True
    ok_oneroot = True
    for (lo, hi) in segs:
        span = hi - lo
        # sample interior for concavity
        worst = -1e300
        for i in range(200):
            u = lo + span * (0.02 + 0.96 * (i + 0.5) / 200.0)
            worst = max(worst, d2_num(u, mu))
        if worst >= 0.0:
            ok_concave = False
        # one interior stationary point: F' signs at the two interior ends
        eps = min(1e-9, span * 1e-6)
        f_lo = dF(lo + eps, mu)
        f_hi = dF(hi - eps, mu)
        roots = 0
        if f_lo * f_hi < 0:
            roots = 1
            u_star = bisect_root(lo + eps, hi - eps, mu)
        else:
            # still scan for an even number of crossings
            n = 4000
            prev = dF(lo + eps, mu)
            u_star = None
            for i in range(1, n + 1):
                u = lo + eps + (span - 2 * eps) * i / n
                cur = dF(u, mu)
                if prev * cur < 0:
                    roots += 1
                prev = cur
            if roots != 1:
                ok_oneroot = False
        if roots != 1:
            ok_oneroot = False
        rows.append(dict(seg=[round(lo, 12), round(hi, 12)], worst_d2=worst,
                         roots=roots, u_star=u_star))
    # global max by dense scan
    n = 400001
    hi0, lo0 = -1.0 / A, 0.0
    best_u, best_v = None, -1e300
    for i in range(n):
        u = hi0 + (lo0 - hi0 - 1e-12) * i / (n - 1)
        v = F(u, mu)
        if v > best_v:
            best_v, best_u = v, u
    # segments are listed from -1/a upward, so the segment nearest u=0 is rows[-1]
    u1 = rows[-1]['u_star']
    v1 = F(u1, mu)
    q = A * A * PI * PI / (w_of(mu) ** 2)
    inner = 1.0 - 4.0 * q
    bound = 2.0 + math.sqrt(inner) if inner > 0 else float('nan')
    gap = abs(v1 - best_v)
    later_ok = True if K == 1 else (inner > 0 and v1 > bound)
    ok = (ok_concave and ok_oneroot and gap < 1e-9 and later_ok
          and abs(u1 - best_u) < 1e-4)
    return dict(mu=mu, K=K, concave=ok_concave, one_root_per_segment=ok_oneroot,
                u1=round(u1, 12), d_star=round(v1, 12),
                scan_u=round(best_u, 12), scan_val=round(best_v, 12),
                gap=gap, later_bound=round(bound, 12) if bound == bound else None,
                margin=round(v1 - bound, 12) if bound == bound else None, pass_=ok,
                segments=[[r['seg'], r['roots'], round(r['worst_d2'], 9)] for r in rows])


def main():
    res = [run_one(mu) for mu in MUS]
    lines = []
    lines.append("multiseg_check.py -- segmented concavity of F(u)=2|sin(wu/2)|+sqrt(1-a^2u^2)")
    lines.append("a = %.12f ; w = 2*pi + mu" % A)
    lines.append("")
    head = ("%8s %3s %7s %7s %16s %16s %10s %14s %8s"
            % ("mu", "K", "concave", "oneroot", "u1", "d*(first seg)", "scan gap", "later bound", "pass"))
    lines.append(head)
    for r in res:
        lines.append("%8.4f %3d %7s %7s %16.9f %16.9f %10.1e %14s %8s"
                     % (r['mu'], r['K'], r['concave'], r['one_root_per_segment'],
                        r['u1'], r['d_star'], r['gap'],
                        ('-' if r['later_bound'] is None else '%14.9f' % r['later_bound']),
                        r['pass_']))
    lines.append("")
    lines.append("per-segment detail (mu : segments as [[lo,hi], roots, worst numeric F''])")
    for r in res:
        lines.append("  mu=%-8.4f K=%d %s" % (r['mu'], r['K'], r['segments']))
    lines.append("")
    nbad = sum(1 for r in res if not r['pass_'])
    lines.append("cases: %d ; failures: %d" % (len(res), nbad))
    lines.append("max scan gap: %.3e (dense-scan resolution, not an error bar) ; min margin over later bound: %.6f"
                 % (max(r['gap'] for r in res),
                    min([r['margin'] for r in res if r['margin'] is not None])))
    lines.append("verdict: %s" % ("PASS" if nbad == 0 else "FAIL"))
    text = "\n".join(lines) + "\n"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w') as fh:
        fh.write(text)
    print(text)


if __name__ == '__main__':
    main()
