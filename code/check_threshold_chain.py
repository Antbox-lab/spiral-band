#!/usr/bin/env python3
"""Paper I check: every residual the threshold chain reports.

T1 closed-form threshold and its stationarity residual, T2 four radii,
T3 the operational check of R**, T5 three band lengths at two values of mu,
T8 the end-truncation identity. Writes the same text to
output/threshold_chain.txt.  numpy + scipy only.
"""
import math, os, time
import numpy as np
from scipy.optimize import brentq, minimize_scalar

TAU = 2 * math.pi
a = TAU * 0.7258                              # 4.560335895951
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
    """Multiplicative radius profile of paper I, section 1."""
    return math.exp(KC * (0.5 * (1 + math.erf((s - 4.0) / 0.6 / SQ))
                          - 0.5 * (1 + math.erf(C0 / SQ))))


def dstar(mu=0.0, Rb=1.0, N=200001):
    """Closed-form threshold, evaluated by grid + bounded refinement on [-1/a, 0]."""
    w = TAU + mu
    u = np.linspace(-W, 0.0, N)
    F = 2 * Rb * np.abs(np.sin(w * u / 2)) + np.sqrt(np.maximum(1 - a * a * u * u, 0.0))
    i = int(np.argmax(F))
    lo, hi = u[max(i - 2, 0)], u[min(i + 2, N - 1)]
    r = minimize_scalar(lambda x: -(2 * Rb * abs(math.sin(w * x / 2)) + math.sqrt(1 - a * a * x * x)),
                        bounds=(lo, hi), method="bounded", options={"xatol": 1e-14})
    return -r.fun, r.x


def Rstar(mu):
    """T3, the closed form: K = w^2/a^2, z = (sqrt(K^2+K+1)-1)/K,
    R** = w*sqrt(1-z^2)/a^2 + acos(z)/w.  One valley's on-measure."""
    w = TAU + mu
    K = w * w / (a * a)
    z = (math.sqrt(K * K + K + 1) - 1) / K
    return w * math.sqrt(1 - z * z) / (a * a) + math.acos(z) / w


def on_measure(mu, band, Rfun, k=None, frac=True, M=1200):
    """Measure of s0 in band where some valley is admissible: sum over k of |{m_k < 0}| / length."""
    b0, b1 = band
    w = TAU + mu
    h = math.pi / w

    def m(s0, k):
        c = TAU * k / w - 2 * s0
        lo, hi = max(-W, c - h), min(W, c + h)
        if hi - lo < 1e-12:
            return 9.0

        def D2(u):
            r1 = Rfun(s0 + u)
            r0 = Rfun(s0)
            return a * a * u * u + r1 * r1 + r0 * r0 - 2 * r1 * r0 * math.cos(w * (2 * s0 + u))
        return minimize_scalar(D2, bounds=(lo, hi), method="bounded", options={"xatol": 1e-13}).fun - 1.0

    s0s = b0 + (b1 - b0) * (np.arange(M) + 0.5) / M
    if k is not None:
        kmin, kmax = k, k + 1
    else:
        kmax = int(math.ceil(w * (2 * b1 + W + h) / TAU)) + 2
        kmin = int(math.floor(w * (2 * b0 - W - h) / TAU)) - 2
    total = 0.0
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
    return total / (b1 - b0) if frac else total


t0 = time.time()
out("=== paper I: the threshold chain, residuals ===")
out()

out("[T1] closed-form threshold at R = 1")
d, u = dstar()
out("     d* = %.12f   (nominal 1.649924750458, diff %+.1e)" % (d, d - 1.649924750458))
out("     u* = %.12f   (nominal -0.167907183292, diff %+.1e)" % (u, u + 0.167907183292))
e = 1e-7
Fp = lambda x: 2 * abs(math.sin(TAU * x / 2)) + math.sqrt(1 - a * a * x * x)
out("     stationarity |F'| = %.1e  (numerical derivative, h = 1e-7)" % abs((Fp(u + e) - Fp(u - e)) / (2 * e)))
out()

out("[T2] constant-amplitude rescaling: four radii")
for Rb, ref in ((1.0, 1.649924750458), (1.2531, 1.9140525617), (1.570184436914, 2.2645485699), (2.0, 2.7611826048)):
    dd, _ = dstar(0.0, Rb)
    out("     R_b = %-14.9f d* = %.10f  ref = %.10f  diff %+.1e" % (Rb, dd, ref, dd - ref))
out()

out("[T3] operational check: a valley's on-measure = R**(mu)")
out("     (the tempting G(c) = 0 criterion is polluted by the u = 0 self-root; not used)")
for mu, k in ((0.0, 2), (6.0, 2), (20.0, 9)):
    Rs = Rstar(mu)
    mv = on_measure(mu, (-5.0, 5.0), lambda s: 1.0, k=k, frac=False)
    out("     mu = %5.1f  k = %d  R** = %.12f   valley measure = %.12f   diff %+.1e" % (mu, k, Rs, mv, mv - Rs))
out()

out("[T5] long band is long: three lengths, two values of mu (residual in <#>)")
for mu in (0.0, 6.0):
    w = TAU + mu
    T = Rstar(mu) * w / math.pi
    for band in ((-5.0, 5.0), (-15.0, 15.0), (-40.0, 40.0), (L0, L1)):
        mv = on_measure(mu, band, lambda s: 1.0)
        out("     mu=%4.1f band=[%6.1f,%5.1f]  <#> = %.12f   T** = %.12f   diff %+.1e" % (mu, band[0], band[1], mv, T, mv - T))
out()

out("[T8] end truncation at eps = 0 is 1/6")
out("     arccos(1/2)/omega = %.15f   1/6 = %.15f   diff %+.1e" % (math.acos(0.5) / TAU, 1 / 6, math.acos(0.5) / TAU - 1 / 6))
out()
out("elapsed %.1f s" % (time.time() - t0))

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "threshold_chain.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
