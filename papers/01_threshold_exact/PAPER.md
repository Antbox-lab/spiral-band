# The tangent band, I: the exact threshold

**What the threshold of a spiral band on a surface of revolution is, exactly — as a closed form, not as a scanned curve.**

ANTBOX LAB 知 & 珩 丨 2026-12-28

---

## Abstract

A band of spirals wound on a surface of revolution has a *threshold*: the largest displacement along the band that still lets a point find a partner on the band. We compute it exactly. The threshold is a one‑dimensional maximum, the direction layer collapses by monotonicity, the remaining function is strictly concave, and the value is algebraic in the band parameters to machine precision (residuals $10^{-14}$–$10^{-11}$, no parameter is fitted). The same computation, rescaled, covers constant‑amplitude bands of every radius, and the appearance of a second partner has its own closed form, $\Phi(\psi)=\pi$, whose root sits $8.7\times10^{-3}$ below $\pi^2-1$.

The whole chain — threshold, rescaling, second partner, tail equality, band mean — is carried by equations, and the numerics report residuals only. The corrections that produced these numbers are logged in `CHANGELOG.md`.

## 1. Setting

A band of parameter range $s_0\in[0.3,\,7.5]$, $\Delta s=7.2$, wound with frequency $\omega=2\pi+\mu$ on a surface of revolution whose radius profile is multiplicative,

$$R(s)=\exp\left(0.3\sqrt{2\pi}\cdot 0.6\left[\Phi_{N}\left(\frac{s-4}{0.6}\right)-\Phi_{N}\left(\frac{-4}{0.6}\right)\right]\right),\qquad \Phi_{N}=\text{standard normal cdf},$$

with $R(0.3)=1$, $R(4)=1.2531$, $R(7.5)=1.570184436914$. Parameters: $R_0=1$, $k=0.7258$, $a=4.560335895951$, $1/a=0.219282$. The admissibility window is $|u|\le 1/a$.

For a point $s_0$ and an integer valley index $k$, the squared distance to the $k$‑th candidate is written

$$D_2(u)=|v|^2+2\,v\cdot T+|T|^2,\qquad v=\Delta(u)\ \text{(along‑band offset)},\ T=T(u)\ \text{(cross‑band offset)}.$$

A partner exists iff $\min_{|u|\le1/a}D_2(u)<1$. $D_2$ is even in the band index, which is why only non‑negative $k$ are tabulated below.

## 2. The direction layer collapses

Write $W$ for the part of $D_2$ that does not depend on the free direction and $g$ for the part that does, so that the minimisation over the direction is

$$d^\ast=\max_{|u|\le 1/a}\left[-g+\sqrt{g^2+1-W}\right]=:\max_{|u|\le1/a}H(g(u)).$$

$H$ is strictly decreasing in $g$ for $1-W>0$: differentiating, $H'(g)=-1+g/\sqrt{g^2+1-W}<0$. Hence "optimise over the free direction and over $u$" is **not** a two‑dimensional search; the direction layer is removed, and $g$ is driven to its extreme.

> **T1.** $d^\ast=\max_{|u|\le1/a}\left[|\Delta(u;s_0)|+\sqrt{1-a^2u^2}\right]$ as a closed form; the maximiser is a root of three coupled stationarity equations; the residual of those equations is $0$ to machine precision, and the Hessian of the reduced problem has minimum eigenvalue $+2.66$ at the maximiser.

Numbers: $d^\ast=1.649924750458$, $u^\ast=-0.167907183292$, $A^\ast=0.527495973514$, $x^\ast=-1.054991947029$. Total‑check residual against an independent root‑finder: $-7.5\times10^{-14}$ in $d^\ast$, $2.5\times10^{-9}$ in $u^\ast$.

**Strict concavity.** The reduced objective $G$ satisfies $G''<0$ on the admissible window, so the unique stationary point is the global maximum. This matters twice: it makes the value *exact* rather than "the best of the candidates scanned", and it turns the partner bound from a count into a proof.

## 3. Constant‑amplitude rescaling

> **T2.** For a constant‑amplitude band of radius $R_b$, the threshold is the same function at rescaled arguments:
> $$d^\ast(R_b)=R_b\,\delta^\ast\left(k'=a/(\omega R_b),\ 1/R_b^2\right).$$
> The substitution must be made in **both** places at once; a one‑place substitution does not hold.

| $R_b$ | $d^\ast$ | residual vs. root‑finder |
|---:|---:|---:|
| 1 | 1.6499247505 | $\le 9\times10^{-16}$ |
| 1.2531 | 1.9140525617 | $\le 9\times10^{-16}$ |
| 1.5702 | 2.2645485699 | $\le 9\times10^{-16}$ |
| 2 | 2.7611826048 | $\le 9\times10^{-16}$ |



## 4. Where a second partner appears

> **T3.** With $K=\omega^2/a^2$ and $z=\cos\psi$, the boundary of the on‑region satisfies
> $$K(1-z^2)=2z-1,\qquad z=\frac{\sqrt{K^2+K+1}-1}{K},\qquad R^{\ast\ast}=\frac{\omega\sqrt{1-z^2}}{a^2}+\frac{\arccos z}{\omega},$$
> and $R^{\ast\ast}$ is the unique solution of the last equation, with $K=\omega^2/a^2$ fixed by $\omega$ alone.

$R^{\ast\ast}$ is the **on‑measure of one valley**, in units of $s_0$ — not a fraction of the band. Valleys occur at density $\omega/\pi$ along the band, which is exactly why the mean count is $\langle N\rangle=R^{\ast\ast}\omega/\pi$ (T5) rather than $R^{\ast\ast}$. Values: $R^{\ast\ast}(0)=0.272419374281389$, $R^{\ast\ast}(2)=0.250920016222$, $R^{\ast\ast}(6)=0.234055257726$, $R^{\ast\ast}(10)=0.227770831157$, $R^{\ast\ast}(20)=0.222566343741$, $R^{\ast\ast}(50)=0.220001102306294$, $R^{\ast\ast}(100)=0.219483885233794$.

**Verification is operational, not algebraic.** The tempting criterion $G(c)=0$ is polluted by the self‑root $u=0$ (where $D_2\equiv0$ for small phase), so it cannot be used. Instead, the on‑measure of a single valley computed by the boundary‑root method (§6 of paper II) is compared with $R^{\ast\ast}(\mu)$ at $\mu=0,6,20$ (valleys $k=2,2,9$): agreement $\le2.5\times10^{-14}$.

> **T4.** The second partner first appears where
> $$\Phi(\psi)=\frac{2\cos\psi-1}{\sin\psi}+\psi=\pi,$$
> which has the unique root $\psi^\ast=0.323641271614012$, giving $K^\ast=8.860900200914$, $\omega_c=13.574872361935$, $\mu_c=7.291687054755$; then $T^{\ast\ast}=\omega_c R^{\ast\ast}(\omega_c)/\pi=1+10^{-15}$.

With $\psi_\rho=0.323494145130013$ the inequality $\psi^\ast>\psi_\rho$ gives $\Phi(\psi_\rho)-\pi=+0.001383755>0$ and hence

$$K^\ast=8.860900200914<\pi^2-1=8.869604401089,\qquad \delta=\pi^2-1-K^\ast=0.008704200 .$$

The window $|u|\le1/a$ first spans one full turn at $\mu_c=\pi(a-2)$; this is not a partner‑count boundary and never binds here (CHANGELOG C3).

## 5. The mean over a long band

> **T5.** For $R\equiv1$ the mean partner number over a **long** band is
> $$\bar\rho_2=2+2\,\frac{R^{\ast\ast}\omega}{\pi}.$$

Long means long, and the convergence is only asymptotic in $\mu$: at $\mu=0$ the three lengths $[-5,5]$, $[-15,15]$, $[-40,40]$ agree with the formula to $\sim10^{-15}$ (the band ends then align with valley spacing), but at $\mu=6$ the residuals in $\langle N\rangle$ are $-2.3\times10^{-3}$, $-5.1\times10^{-4}$, $+2.1\times10^{-4}$ — they decay with length, they do not vanish. On the working band $[0.3,7.5]$ the formula is high by $+0.7$\% at $\mu=0$ — the two end valleys are cut in half ($k=1$ keeps $0.272419$, $k=15$ keeps $0.093094$). So $T^{\ast\ast}$ is a **translation average of a long band**, not an identity for an arbitrary band; the zero error at $\mu=0$ on some bands is the special case where the band ends align with valley spacing.

## 6. The tail is an equality

> **T6.** When the radius stops changing, the threshold stops changing with the band index, so
> $$d^\ast_{\rm tail}=2.264548570$$
> is an identity, not an approximation: $D_2$ is term‑by‑term identical for the last valleys because $R_0=R_\varepsilon$. Residual $7.6\times10^{-9}$ is the root‑finder's own tolerance, not a modelling gap.

## 7. What is still open

- **General $R$: the threshold as a function of $s_0$.** No closed form exists. The value is computed exactly by a piecewise evaluation (§8): the window is shorter than one valley spacing, so at most two segments per point, one root find each, matching a dense scan to $1.5\times10^{-9}$. The cusps sit at segment endpoints, which is what makes the split exact; a positive‑curvature sliver next to each cusp ($0.3$\% of sampled points) means the exactness is numerical, not a proof. The two‑sided bracket of §8 is kept as an analytic check.
- **$\mu>20$** untested; the $\omega\to\infty$ asymptote $2+2\omega/(\pi a)$ is established in magnitude only.
- **End effects** have no general formula; only the $\mu=0$ per‑valley ledger exists (paper II, §5).

## 8. The bracket (L1)

> **L1.** $D_0\le d^\ast\le D_2$, where $D_0=g(R_{\rm eff})$ uses the geometric mean $R_{\rm eff}=\sqrt{R_1R_0}$ and $D_2$ adds the $\Delta R^2$ correction. On the working band the bracket is $1.738\times10^{-3}$ wide, i.e. $0.0896$\% of $d^\ast$ at $s_0\approx3.99$; taking the upper end costs a relative error $\le5.7\times10^{-7}$ in $D_2$.

The bracket is an analytic check, not the value: the value itself is computed exactly by the piecewise evaluation described in §7 (two segments at most, one root find each, $1.5\times10^{-9}$ against a dense scan).

## 9. Reproduce

Pure Python 3 + NumPy/SciPy, no data files, no GPU, no fitting. Each theorem has a single script that prints the residual it is checked by:

| what | residual reported |
|---|---|
| T1 stationarity + Hessian | $0$; $+2.66$; $d^\ast$ to $10^{-14}$ |
| T2 four radii | $\le9\times10^{-16}$ |
| T3 three $\mu$ vs $R^{\ast\ast}$ | $\le2.5\times10^{-14}$ |
| T4 $\Phi$ root | $T^{\ast\ast}(\mu_c)-1=10^{-15}$ |
| T5 three band lengths | $\sim10^{-15}$ at $\mu=0$; $2.3\times10^{-3}\to2.1\times10^{-4}$ at $\mu=6$ |
| T6 tail | $7.6\times10^{-9}$ |

Corrections behind any number here, with their dates, are in `CHANGELOG.md`.

## 10. Scope

Synthetic bands only: no measured surface, no real spiral. The radius profile is a stipulated smooth bump, not a fit to anything. The claim is about this band family and any family obtained from it by the rescaling of T2 — not about vortex geometry in general.

---

*Companion: **paper II**, the partner count — two‑valued, even, and mean‑tabulated by boundary roots. The two papers share §1's setting; this one can be read alone.*
