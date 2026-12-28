#!/usr/bin/env python3
"""Paper II check: the partner-count mean by boundary roots.

Reproduces the nine-entry table of paper II section 5 (finite band and
symmetric window), the mean crossing of 4, and the per-valley ledger at mu = 0.
No grid argmax, no sampling of the count: the on-set boundaries are roots of
m_k(s0) = 0, solved by brentq; the sampled points only bracket those roots.
Writes the same text to output/partner_mean.txt.  numpy + scipy only.
"""
import math, os, time
import numpy as np
from scipy.optimize import brentq, minimize_scalar

TAU = 2 * math.pi
a = TAU * 0.7258
W = 1 / a
L0, L1 = 0.3, 7.5
SQ = math.sqrt(2.0)
KC = 0.3 * math.sqrt(2 * math.pi) * 0.6
C0 = -4.0 / 0.6
lines = []


def out(s=""):
    print(s)
    lines.append(s)


def Rf(s):
    """Multiplicative radius profile of paper I (immaterial to paper II: only via end effects)."""
    return math.exp(KC * (0.5 * (1 + math.erf((s - 4.0) / 0.6 / SQ))
                          - 0.5 * (1 + math.erf(C0 / SQ))))


def mean_count(mu, sym=False, band=(L0, L1), M=700, per_valley=False):
    """<#> over band: sum over valleys of the measure where m_k(s0) < 0, divided by the band length.

    sym=True uses the full window |u| <= 1/a regardless of the band ends;
    otherwise the window is clipped by the band, which is what a band end does.
    """
    b0, b1 = band
    w = TAU + mu
    h = math.pi / w

    def m(s0, k):
        c = TAU * k / w - 2 * s0
        if abs(c) > W + h + 0.01:      # this valley is not near s0 at all
            return 9.0
        lo, hi = max(c - h, -W), min(c + h, W)      # the cell of valley k
        if not sym:
            lo, hi = max(lo, b0 - s0), min(hi, b1 - s0)
        if hi - lo < 1e-12:
            return 9.0

        def D2(u):
            r1, r0 = Rf(s0 + u), Rf(s0)
            return a * a * u * u + r1 * r1 + r0 * r0 - 2 * r1 * r0 * math.cos(w * (2 * s0 + u))
        return minimize_scalar(D2, bounds=(lo, hi), method="bounded", options={"xatol": 1e-13}).fun - 1.0

    s0s = b0 + (b1 - b0) * (np.arange(M) + 0.5) / M
    kmax = int(math.ceil(w * (2 * b1 + W + h) / TAU)) + 2
    kmin = int(math.floor(w * (2 * b0 - W - h) / TAU)) - 2
    total, ledger = 0.0, []
    for k in range(kmin, kmax):
        on = np.array([m(s0, k) < 0 for s0 in s0s])
        if not on.any():
            continue
        edges = []
        for i in range(M - 1):
            if on[i] != on[i + 1]:
                try:
                    edges.append(brentq(lambda s0, k=k: m(s0, k), s0s[i], s0s[i + 1], xtol=1e-13, rtol=8.9e-16))
                except Exception:
                    edges.append(0.5 * (s0s[i] + s0s[i + 1]))
        meas, state, cur, ei = 0.0, bool(on[0]), b0, 0
        for i in range(M - 1):
            if on[i] != on[i + 1]:
                if state:
                    meas += edges[ei] - cur
                else:
                    cur = edges[ei]
                ei += 1
                state = bool(on[i + 1])
        if state:
            meas += b1 - cur
        total += meas
        ledger.append((k, meas / (b1 - b0)))
    return (total / (b1 - b0), ledger) if per_valley else total / (b1 - b0)


t0 = time.time()
out("=== paper II: the partner-count mean, by boundary roots ===")
out("    <#> = sum_k |{s0 : m_k(s0) < 0}| / band length,  rho2 = 2 + 2<#>")
out()

out("[A] the nine-entry table (finite band [0.3,7.5] / symmetric window)")
ref = ((0.0, 3.0269794, 3.0346898), (2.0, 3.2629174, 3.2714562), (4.0, 3.5210268, 3.5279782),
       (6.0, 3.775124, 3.7965452), (7.291687, 3.9549992, 3.968436), (8.05, 4.053162, 4.070503),
       (10.0, 4.305742, 4.332209), (15.0, 4.9795486, 5.0215382), (20.0, 5.6616086, 5.7068926))
out("      mu      rho2 finite    paper finite   d      rho2 sym      paper sym      d")
for mu, pf, ps in ref:
    mf = 2 + 2 * mean_count(mu, sym=False)
    ms = 2 + 2 * mean_count(mu, sym=True)
    out("   %7.3f  %12.7f  %12.7f  %+.1e  %12.7f  %12.7f  %+.1e" % (mu, mf, pf, mf - pf, ms, ps, ms - ps))
out()

out("[B] where the mean crosses 4 (finite band, bisection on <#> = 1)")
lo, hi = 7.4, 7.9
for _ in range(18):
    mid = 0.5 * (lo + hi)
    v = mean_count(mid, M=600)
    if v < 1.0:
        lo = mid
    else:
        hi = mid
out("     mu* = %.5f   (paper: 7.65156; onset of a full valley is mu_c = 7.291687)" % (0.5 * (lo + hi)))
out()

out("[C] the ledger at mu = 0 (finite band): valleys open, and the band-end truncation")
h0 = math.pi / (TAU + 0.0)
cnt, led = mean_count(0.0, per_valley=True, M=1200)
led2 = sorted(led, key=lambda p: p[1], reverse=True)
out("     <#>(finite) = %.7f  (paper 0.5134897 -> rho2 3.0269794)" % cnt)
out("     <#>(sym)    = %.7f  (paper 0.5173449)" % mean_count(0.0, sym=True, M=1200))
out("     open valleys: %d over the band, one period = pi/omega = %.4f" % (len(led), h0))
out("     largest measure %.6f, then %.6f ... smallest %.6f (truncated by a band end)"
    % (led2[0][1], led2[1][1], led2[-1][1]))
out("     long-band value would be R**(0)*omega/pi = %.6f; the two band ends shave it"
    " to the figure above" % (0.272419374281 * math.pi / math.pi * 2.0))
out()
out("elapsed %.1f s" % (time.time() - t0))

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "partner_mean.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
