# 一般剖面 R(s)：弦长显式、工作带凹性、越门细条机制
# (1) |Delta|^2 = 4 R1 R0 sin^2(wu/2) + (R1-R0)^2 对复平面弦长逐点核
# (2) K=1 的档（mu < mu_pi）：F'' 全负、每点驻点唯一
# (3) K>=2 的档（mu > mu_pi）：窗内 |sin| 零点处 |Delta| = |R1-R0| 很小，
#     |Delta|'' ~ R^2 w^2 / (2|R1-R0|)，即正曲率细条的机制与量级
import numpy as np
from scipy.stats import norm

a = 4.560335895951
W = 1.0 / a
MU_PI = 2*np.pi*(a-1)

def R(s):
    return np.exp(0.3*np.sqrt(2*np.pi)*0.6*(norm.cdf((s-4)/0.6)-norm.cdf(-4/0.6)))

def z(s, w):
    return R(s)*np.exp(1j*w*s)

def chord_exact(u, s0, w):
    return np.abs(z(s0+u, w) - z(s0, w))

def chord(u, s0, w):
    R0 = R(s0); R1 = R(s0+u)
    s = np.sin(w*u/2)
    return np.sqrt(4*R1*R0*s*s + (R1-R0)**2)

def F(u, s0, w):
    return chord(u, s0, w) + np.sqrt(1 - a*a*u*u)

print('a=%.12f  1/a=%.6f  mu_pi=2*pi*(a-1)=%.6f' % (a, W, MU_PI))

# ---- (1) 弦长显式 ----
print('\n[1] chord closed form: max |closed - exact|')
worst = 0.0
for mu in [0, 3, 7.5, 50]:
    w = 2*np.pi + mu
    for s0 in np.linspace(0.3, 7.5, 201):
        us = np.linspace(-W, W, 2001)
        d = np.max(np.abs(chord(us, s0, w) - chord_exact(us, s0, w)))
        worst = max(worst, d)
print('  worst over mu in {0,3,7.5,50} x 201 s0 x 2001 u : %.3e' % worst)

# ---- (2)(3) 凹性与驻点数 ----
def scan(mu, ns0=181, nu=6001, h=1e-5):
    w = 2*np.pi + mu
    K = int(np.ceil(w/(2*a*np.pi) - 1e-12))
    zero_in = (2*np.pi/w) <= W
    us = np.linspace(-W+1e-4, -1e-4, nu)
    f2max = -1e18; loc = (None, None); npos = 0; npts = 0; roots_max = 0
    for s0 in np.linspace(0.3, 7.5, ns0):
        f2 = (F(us+h, s0, w) - 2*F(us, s0, w) + F(us-h, s0, w))/(h*h)
        dF = (F(us+h, s0, w) - F(us-h, s0, w))/(2*h)
        i = int(np.argmax(f2))
        npts += f2.size
        npos += int(np.sum(f2 > 0))
        if f2[i] > f2max:
            f2max = float(f2[i]); loc = (float(s0), float(us[i]))
        roots_max = max(roots_max, int(np.sum(dF[1:]*dF[:-1] < 0)))
    return K, zero_in, f2max, loc, npos, npts, roots_max

print('\n[2] crossing-free band (K=1): F-prime-prime sign, one stationary point per s0')
print('%8s %4s %8s %12s %10s %10s %10s %6s' % ('mu','K','zeroin','F2max','s0','u','pos/tot','roots'))
for mu in [0, 2, 4, 6, 7.291687, 7.5, 11.185, 15, 20]:
    K, zi, f2m, loc, npos, npts, rmax = scan(mu)
    print('%8.4f %4d %8d %12.4f %10.4f %10.6f %10d %6d' % (mu, K, int(zi), f2m, loc[0], loc[1], npos, rmax))
    print('%38s total sampled points %d' % ('', npts))

print('\n[3] past the gate (K>=2): the thin strip and its mechanism')
print('%8s %4s %8s %12s %10s %10s %12s %14s' % ('mu','K','zeroin','F2max','s0','u','|R1-R0|','pred R^2w^2/2|D|'))
for mu in [22.370, 25, 29.4725, 30, 36.70, 50, 75, 100]:
    K, zi, f2m, loc, npos, npts, rmax = scan(mu, ns0=91, nu=4001)
    s0, u = loc
    w = 2*np.pi + mu
    D = abs(R(s0+u) - R(s0))
    pred = R(s0)**2*w*w/(2*D) if D > 0 else float('inf')
    print('%8.4f %4d %8d %12.3e %10.4f %10.6f %12.3e %14.3e' % (mu, K, int(zi), f2m, s0, u, D, pred))
    print('%38s positive points %d / %d' % ('', npos, npts))

print('\ncheck: zero inside window iff mu > mu_pi = %.6f' % MU_PI)
for mu in [22.0, 22.370, 22.5]:
    w = 2*np.pi + mu
    print('  mu=%.3f  K=%d  2pi/w=%.6f  1/a=%.6f  inwindow=%s' % (mu, int(np.ceil(w/(2*a*np.pi))), 2*np.pi/w, W, (2*np.pi/w) <= W))

# ---- (4) smoothness: where the cusp of the R=1 case goes ----
print('\n[4] |Delta| at the |sin| zeros equals |R1-R0|; |Delta|=0 only where sin and R1-R0 vanish together')
worst4 = 0.0
for mu in [0, 7.5, 25, 50]:
    w = 2*np.pi + mu
    for k in range(-6, 7):
        u = 2*np.pi*k/w
        if abs(u) > W: continue
        for s0 in np.linspace(0.3, 7.5, 37):
            R0 = R(s0); R1 = R(s0+u)
            worst4 = max(worst4, abs(chord(u, s0, w) - abs(R1-R0)))
print('  max | |Delta| - |R1-R0| | over zeros inside the window : %.3e' % worst4)
locs = []
for s0 in np.linspace(0.3, 7.5, 145):
    us = np.linspace(-W, W, 8001)
    d = chord(us, s0, 2*np.pi)
    idx = np.where(d < 1e-9)[0]
    if idx.size:
        locs.append((round(s0, 4), [round(float(us[i]), 5) for i in idx]))
print('  u with |Delta| < 1e-9 (mu=0, 145 s0): first five =', locs[:5])
print('  ... 8-2s0 at s0=4.00 / 4.05 / 3.95 :', round(8-2*4.00, 5), round(8-2*4.05, 5), round(8-2*3.95, 5))

# ---- (5) min |sin(wu/2)| on the window, as mu grows ----
print('\n[5] min |sin(wu/2)| over the window (attained at the window end)')
print('%8s %10s %10s' % ('mu', 'w/(2a)', 'min|sin|'))
for mu in [0, 2, 4, 6, 7.5, 8.0435, 10, 15, 20, 22.370250]:
    w = 2*np.pi + mu
    x = w/(2*a)
    v = np.sin(x) if x <= np.pi/2 else np.sin(x)
    print('%8.4f %10.4f %10.4f' % (mu, x, abs(v)))
