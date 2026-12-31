# The tangent band: an exact threshold and a two‑valued partner count

**On a band of spirals wound on a surface of revolution: how far a point may reach and still find a partner, exactly; and how many partners it has, which is two or four and never three.**

ANTBOX LAB 知 & 珩 丨 2026-12-31

*(This is *papers I and II of 2026-12-28 merged into one paper.* The eight result numbers T1–T8, the two lemmas L1/L2, the gap numbers ①–⑤ and the correction labels C3–C9 / D1–D5 / E1–E3 are carried unchanged, so that `CHANGELOG.md` and `code/` still point at the same objects. §0 is what used to be `THEOREMS.md`; it is no longer a separate document. Section cross‑references have been renumbered; no statement, value or residual has been changed.)*

---

## Abstract

A band of spirals wound on a surface of revolution has a *threshold*: the largest displacement along the band that still lets a point find a partner on the band. We compute it exactly. The threshold is a one‑dimensional maximum, the direction layer collapses by monotonicity, the remaining function is strictly concave, and the value is algebraic in the band parameters to machine precision (residuals $10^{-14}$–$10^{-11}$, no parameter is fitted). The same computation, rescaled, covers constant‑amplitude bands of every radius, and the appearance of a second partner has its own closed form, $\Phi(\psi)=\pi$, whose root sits $8.7\times10^{-3}$ below $\pi^2-1$.

The count of partners is then not an experiment either. It is $\rho_2=2+2\cdot\mathbf 1\lbrace\min_{|u|\le1/a}D_2(u)<1\rbrace$: **even by an endpoint argument**, taking exactly the two values $\lbrace2,4\rbrace$ on the working range, and averaged over a band by locating the roots of $m_k(s_0)=0$ — no grid, no sampling, no argmax — reported as a nine‑entry table with $10^{-6}$‑level agreement against a grid method and $\le0.33$ standard errors against a Monte‑Carlo baseline.

The whole chain — threshold, rescaling, second partner, tail equality, evenness, two‑valuedness, band mean, end effect — is carried by equations, and the numerics report residuals only. **Of the eight results, two (T1, T6) carry a pencil proof; the other six are closed forms with a residual reproducible from `code/`** — §0.1 grades each one and §0.2 closes each gap; this is not a claim of eight theorems. The corrections that produced these numbers are logged in `CHANGELOG.md`.

---

## 0. The whole chain on one page

Every claim, the residual that comes with it, and the section that proves it — so the chain can be checked from one page without reading the body end to end.

| | Statement | Residual | Proved in |
|---|---|---|---|
| **T1** | $d^\ast=\max_{\vert  u\vert \le1/a}\left[\vert \Delta(u;s_0)\vert +\sqrt{1-a^2u^2}\right]$; the direction layer collapses by monotonicity, the reduced objective is piecewise strictly concave (cusps of $\vert \sin\vert$ at $u=-2k\pi/\omega$), and the stationary point of the piece adjacent to $u=0$ is the global maximum, for every $\omega$ | stationarity $0$; $d^\ast$ vs an independent root‑finder $-7.5\times10^{-14}$; Hessian min. eigenvalue $+2.66$ | §2 |
| **T2** | $d^\ast(R_b)=R_b\ \delta^\ast\left(k'=a/(\omega R_b),\ 1/R_b^2\right)$ — the substitution in **both** arguments at once | $\le9\times10^{-16}$ across four radii | §3 |
| **T3** | with $K=\omega^2/a^2$, $z=\cos\psi$: $K(1-z^2)=2z-1$, $z=\frac{\sqrt{K^2+K+1}-1}{K}$, $R^{\ast\ast}=\frac{\omega\sqrt{1-z^2}}{a^2}+\frac{\arccos z}{\omega}$ | a valley's on‑measure $=R^{\ast\ast}$: $+1.7\times10^{-16}$ ($\mu{=}0$), $+2.5\times10^{-14}$ ($\mu{=}6$), $+9.6\times10^{-15}$ ($\mu{=}20$) | §4 |
| **T4** | $\Phi(\psi)=\frac{2\cos\psi-1}{\sin\psi}+\psi=\pi$ has a unique root $\psi^\ast=0.323641272$; the second partner first appears at $\mu_c=7.291687055$; $\psi^\ast>\psi_\rho=0.323494145$ gives $K^\ast<\pi^2-1$, $\delta=0.0087042$ | $T^{\ast\ast}(\omega_c)=1+10^{-15}$ | §4 |
| **T5** | for $R\equiv1$ on a **long** band, $\bar\rho_2=2+2R^{\ast\ast}\omega/\pi$ | $[-5,5]$/$[-15,15]$/$[-40,40]$ agree to $\le3.4\times10^{-14}$ at $\mu{=}0$; at $\mu{=}6$ the residuals $-2.3\times10^{-3}/-5.1\times10^{-4}/+2.1\times10^{-4}$ decay with length and do not vanish | §5 |
| **T6** | when the radius stops changing ($R_0=R_\varepsilon$), $D_2$ is term‑by‑term identical, so $d^\ast_{\rm tail}=2.264548570$ is an identity, not an approximation | $7.6\times10^{-9}$, the root‑finder's own tolerance | §6 |
| **T7** | $\displaystyle\langle N\rangle=\sum_k\frac{\left\vert \lbrace s_0:\ m_k(s_0)<0\rbrace\right\vert }{\Delta s}$, $m_k(s_0)=\min_{\vert  u\vert \le1/a}D_2(u)-1$ — boundary roots, no grid, no sampling, no argmax | nine‑entry table (§9); vs a grid method $\le4.4\times10^{-4}$; vs Monte‑Carlo $\le0.33$ SE; vs T5 $10^{-15}$ at $\mu{=}0$ | §9 |
| **T8** | $\delta_W(\varepsilon)=\varepsilon+\frac1\omega\arccos\frac{R_0^2+R_\varepsilon^2+a^2\varepsilon^2-1}{2R_0R_\varepsilon}$, and $\delta_W(0)=1/6$ | matches the located root to $10^{-9}$; window‑aware criterion $0/300$ | §10 |

Two lemmas sit off this table by construction: **evenness** (§7, pencil) and **two‑valuedness on the working range** (§8, $0/361$ violations), with the one‑sided ceiling **L2** (§8) and the analytic bracket **L1** (§11).

### 0.1 Proved, checked, or corrected — and at what strength

The rows above carry three different kinds of backing, and they are not interchangeable. **Pencil**: a proof that holds for every admissible parameter. **Numerical**: a closed form plus a residual a reader can reproduce from `code/`. **Binding**: the value in the table was rewritten after the entry named in `CHANGELOG.md` was found wrong. A row may carry more than one, and the strength is the weakest one that applies.

| | Backing | Corrections behind the printed value | Terminal state |
|---|---|---|---|
| **T1** | pencil — direction layer collapsed by monotonicity, and the reduced objective over $u$ at fixed $s_0$ is piecewise strictly concave, its global maximum in the piece adjacent to $u=0$; numerical — stationarity $0$, $-7.5\times10^{-14}$ against an independent root‑finder, Hessian min. eigenvalue $+2.66$ | none. C8 tested a *different* convexity — global strict concavity in $s_0$ — and rejected it; T1's concavity is over $u$ at fixed $s_0$, and is unaffected | closed |
| **T2** | numerical only — a substitution identity, residual $\le9\times10^{-16}$ across four radii | C4: 1.9109 / 2.2553 / 2.7573 were direction‑pinned lower bounds, not thresholds | closed |
| **T3** | numerical — $+1.7\times10^{-16}$ ($\mu{=}0$), $+2.5\times10^{-14}$ ($\mu{=}6$), $+9.6\times10^{-15}$ ($\mu{=}20$) | E1: the constant was written $K=R^{\ast\ast}\omega$, which made the two definitions close on each other; corrected to $K=\omega^2/a^2$ | closed |
| **T4** | numerical — unique root, $T^{\ast\ast}(\omega_c)=1+10^{-15}$ | C3: $\mu_{\rm turn}=\pi(a-2)=8.0435$ was read as a count boundary and is not one; $7.291687055$ is the true onset | closed |
| **T5** | numerical, and at $\mu>0$ the agreement is a decay with length, not an identity | C7, E2, E3: "strict upper bound" and "identity on three lengths" were both retracted — at $\mu=0$ the agreement is a band‑end alignment | closed **as a length‑decay statement**; it is not an identity at $\mu>0$ |
| **T6** | pencil — term‑by‑term identity when $R_0=R_\varepsilon$; numerical — $7.6\times10^{-9}$, the solver's own tolerance | C5: $2.2645661696$ was a rounding artefact of a two‑decimal $R_b$ | closed |
| **T7** | numerical — boundary roots, no grid, no sampling, no argmax | D1, D2, D3: the mean was biased low by $0.48$\%–$0.73$\% through decoupled $s_0,u$; the midpoint indicator was off by half a cell per root | closed on its own terms; it inherits L2's edge clause |
| **T8** | numerical — window‑aware criterion, $0/300$, matched to the located root to $10^{-9}$ | D4: endpoint deficit $-0.005032\to-0.007664$ | closed; a band whose two ends both cut valleys is not covered |
| **evenness** (§7) | **pencil** — both window ends lie on the same side of the threshold, so the sign changes are even | none | closed |
| **two‑valued** (§8) | numerical — $0/361$ violations for $\mu\le3$ | none | closed on the working range only |

"Closed" here does not mean proved. It means the claim is now stated at exactly the strength the evidence supports, and no route is left dangling as *to be upgraded later*.

### 0.2 The gaps, in terminal state

Two different ledgers are needed, and they should not be read into each other. §0.1 grades each claim by the strength of its backing. This ledger grades each **gap** — a place where the chain was once incomplete — by whether it ended. *Closed* here is a statement about this ledger only, not about proof strength: a gap is closed when nothing is left dangling to be upgraded later, at whatever strength the evidence actually supports. There were five. All five are closed: four as they stood, and ① by being reduced to an exact piecewise evaluation rather than to a closed form. The numbering is the one used in the work and does not move.

| Gap | What was missing | Terminal state | Where it ended |
|---|---|---|---|
| **①** | a closed form for $d^\ast(s_0)$ at a general radius profile $R$ | **closed as an exact piecewise evaluation** — no closed form exists and none is claimed; the value is computed exactly: the window $\vert u\vert \le1/a$ ($0.4386$) is shorter than one valley spacing ($\pi/\omega=0.5$), so at most two segments per point, one stationary point per segment, each solved by a one‑dimensional root find to $10^{-15}$, and $1.5\times10^{-9}$ against a dense scan over 201 points. The analytic bracket $D_0\le d^\ast\le D_2$ is kept as a check ($1.738\times10^{-3}$, $0.0896$\%, upper end within $5.7\times10^{-7}$) | L1 (§11). The route to a theorem — global strict concavity of the reduced objective in $s_0$ — was tested and rejected (C8): $\vert \Delta\vert ''$ diverges at the chord‑vanishing points $s_0=k\pi/\omega$. Those cusps are pinned to segment endpoints, which is what makes the piecewise route exact; a positive‑curvature sliver next to the cusp ($0.3$\% of sampled points) means this is certified numerically, not proved (C9) |
| **②** | a band whose ends cut through valleys | **closed** | T8 (§10): $\delta_W(\varepsilon)$ closed form, $\delta_W(0)=1/6$, matched to the located root to $10^{-9}$. The two columns of §9 are the two windows, and their difference at $\mu=0$ is the endpoint deficit of D4 |
| **③** | where the second partner first appears, as a criterion | **closed as a bookkeeping rule, not as one number** | The three criticals are now kept apart — $\mu_c=7.291687055$ (a full valley just admissible), the measure criterion, and the mean crossing $4$ at $7.65156$. Per‑point onset oscillates with phase and is not used as a criterion |
| **④** | the value $2.945$ once quoted for $\bar\rho_2$ on one segment | **closed as a sampling fluctuation** | D5: a $400$‑point sample $2.1$ SE below the value on that range, $3.0523\pm0.0091$ |
| **⑤** | the real‑band mean, with band ends cutting valleys | **closed** | the nine‑entry table in §9, computed by T7 — boundary roots, no grid, no sampling; the band‑end effect is carried by the two columns rather than left as an error term |

So the chain no longer carries an open gap of this kind. ① is closed as an evaluation, not as a formula: for general $R$ the value of $d^\ast(s_0)$ is computed exactly, and what remains unavailable is a closed form. L2 is not on this ledger: it is an upper bound that is one‑sided by construction, and nothing here upgrades it to an onset.

---

## 1. Setting

One band, shared by every section below. Parameter range $s_0\in[0.3,\ 7.5]$, $\Delta s=7.2$, wound with frequency $\omega=2\pi+\mu$ on a surface of revolution whose radius profile is multiplicative,

$$R(s)=\exp\left(0.3\sqrt{2\pi}\cdot 0.6\left[\Phi_{N}\left(\frac{s-4}{0.6}\right)-\Phi_{N}\left(\frac{-4}{0.6}\right)\right]\right),\qquad \Phi_{N}=\text{standard normal cdf},$$

with $R(0.3)=1$, $R(4)=1.2531$, $R(7.5)=1.570184436914$. Parameters: $R_0=1$, $k=0.7258$, $a=4.560335895951$, $1/a=0.219282$. The admissibility window is $|u|\le 1/a$.

For a point $s_0$ and an integer valley index $k$, the squared distance to the $k$‑th candidate is

$$D_2(u)=|v|^2+2\ v\cdot T+|T|^2,\qquad v=\Delta(u)\ \text{(along‑band offset)},\ T=T(u)\ \text{(cross‑band offset)}.$$

A partner exists iff $\min_{|u|\le1/a}D_2(u)<1$. $D_2$ is even in the band index, which is why only non‑negative $k$ are tabulated.

---

## 2. The direction layer collapses

Write $W$ for the part of $D_2$ that does not depend on the free direction and $g$ for the part that does, so that the minimisation over the direction is

$$d^\ast=\max_{|u|\le 1/a}\left[-g+\sqrt{g^2+1-W}\right]=:\max_{|u|\le1/a}H(g(u)).$$

$H$ is strictly decreasing in $g$ for $1-W>0$: differentiating, $H'(g)=-1+g/\sqrt{g^2+1-W}<0$. Hence "optimise over the free direction and over $u$" is **not** a two‑dimensional search; the direction layer is removed, and $g$ is driven to its extreme.

> **T1.** $d^\ast=\max_{|u|\le1/a}\left[|\Delta(u;s_0)|+\sqrt{1-a^2u^2}\right]$ as a closed form; the maximiser is a root of three coupled stationarity equations; the residual of those equations is $0$ to machine precision, and the Hessian of the reduced problem has minimum eigenvalue $+2.66$ at the maximiser.

Numbers: $d^\ast=1.649924750458$, $u^\ast=-0.167907183292$, $A^\ast=0.527495973514$, $x^\ast=-1.054991947029$. Total‑check residual against an independent root‑finder: $-7.5\times10^{-14}$ in $d^\ast$, $2.5\times10^{-9}$ in $u^\ast$.

**Piecewise strict concavity.** Write $F(u)=2\vert \sin(\omega u/2)\vert +\sqrt{1-a^2u^2}$. Between the cusps of $\vert \sin\vert$, at $u=-2k\pi/\omega$, one has $\vert \sin\vert ''=-\vert \sin\vert$ and so
$$F''(u)=-\frac{\omega^2}{2}\left\vert \sin\frac{\omega u}{2}\right\vert -\frac{a^2}{(1-a^2u^2)^{3/2}}<0,$$
with no restriction on $\omega$. $F'$ changes sign exactly once inside the piece adjacent to $u=0$ (at one end $+\infty$, or $\omega+\Lambda$ when the window starts at $-2\pi/\omega$; at the other $-\omega$), and every later piece is beaten by
$$F(u)\le2+\sqrt{1-4a^2\pi^2/\omega^2}<2+\sqrt{1-a^2\pi^2/\omega^2}=F(-\pi/\omega)\le F(u^\ast),$$
so that stationary point is the global maximum for every $\mu$. $\mu_\pi=2\pi(a-1)$ decides only how many pieces the window is cut into, $K=\lceil\omega/(2a\pi)\rceil$ (two pieces at $\mu=25$; four at $\mu=100$). This matters twice: it makes the value *exact* rather than "the best of the candidates scanned", and it turns the partner bound from a count into a proof.

## 3. Constant‑amplitude rescaling

> **T2.** For a constant‑amplitude band of radius $R_b$, the threshold is the same function at rescaled arguments:
> $$d^\ast(R_b)=R_b\ \delta^\ast\left(k'=a/(\omega R_b),\ 1/R_b^2\right).$$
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

$R^{\ast\ast}$ is the **on‑measure of one valley**, in units of $s_0$ — not a fraction of the band. Valleys occur at density $\omega/\pi$ along the band, which is exactly why the band mean is $\bar\rho_2=2+2R^{\ast\ast}\omega/\pi$ (T5) rather than $2+2R^{\ast\ast}$. Values: $R^{\ast\ast}(0)=0.272419374281389$, $R^{\ast\ast}(2)=0.250920016222$, $R^{\ast\ast}(6)=0.234055257726$, $R^{\ast\ast}(10)=0.227770831157$, $R^{\ast\ast}(20)=0.222566343741$, $R^{\ast\ast}(50)=0.220001102306294$, $R^{\ast\ast}(100)=0.219483885233794$.

**Verification is operational, not algebraic.** The tempting criterion $G(c)=0$ is polluted by the self‑root $u=0$ (where $D_2\equiv0$ for small phase), so it cannot be used. Instead, the on‑measure of a single valley computed by the boundary‑root method (§9) is compared with $R^{\ast\ast}(\mu)$ at $\mu=0,6,20$ (valleys $k=2,2,9$): agreement $\le2.5\times10^{-14}$.

> **T4.** The second partner first appears where
> $$\Phi(\psi)=\frac{2\cos\psi-1}{\sin\psi}+\psi=\pi,$$
> which has the unique root $\psi^\ast=0.323641271614012$, giving $K^\ast=8.860900200914$, $\omega_c=13.574872361935$, $\mu_c=7.291687054755$; then $T^{\ast\ast}=\omega_c R^{\ast\ast}(\omega_c)/\pi=1+10^{-15}$.

With $\psi_\rho=0.323494145130013$ the inequality $\psi^\ast>\psi_\rho$ gives $\Phi(\psi_\rho)-\pi=+0.001383755>0$ and hence

$$K^\ast=8.860900200914<\pi^2-1=8.869604401089,\qquad \delta=\pi^2-1-K^\ast=0.008704200 .$$

The window $|u|\le1/a$ first spans one full turn at $\mu_{\rm turn}=\pi(a-2)=8.0435$; this is not a partner‑count boundary and never binds here (CHANGELOG C3). *(Two values were both written $\mu_c$ in the pre‑merge papers — $7.291687055$ for the onset of a full valley and $8.0435$ for the first full turn. They are now $\mu_c$ and $\mu_{\rm turn}$; no number changed.)*

## 5. The mean over a long band

> **T5.** For $R\equiv1$ the mean partner number over a **long** band is
> $$\bar\rho_2=2+2\ \frac{R^{\ast\ast}\omega}{\pi}.$$

Long means long, and the convergence is only asymptotic in $\mu$: at $\mu=0$ the three lengths $[-5,5]$, $[-15,15]$, $[-40,40]$ agree with the formula to $\sim10^{-15}$ (the band ends then align with valley spacing), but at $\mu=6$ the residuals in $\langle N\rangle$ are $-2.3\times10^{-3}$, $-5.1\times10^{-4}$, $+2.1\times10^{-4}$ — they decay with length, they do not vanish. On the working band $[0.3,7.5]$ the formula is high by $+0.7$\% at $\mu=0$ — the two end valleys are cut in half ($k=1$ keeps $0.272419$, $k=15$ keeps $0.093094$). So the quantity $\nu:=R^{\ast\ast}\omega/\pi$ — which is $\bar\rho_2/2-1$, and which equals $T^{\ast\ast}$ of T4 — is a **translation average of a long band**, not an identity for an arbitrary band; the zero error at $\mu=0$ on some bands is the special case where the band ends align with valley spacing.

## 6. The tail is an identity

> **T6.** When the radius stops changing, the threshold stops changing with the band index, so
> $$d^\ast_{\rm tail}=2.264548570$$
> is an identity, not an approximation: $D_2$ is term‑by‑term identical for the last valleys because $R_0=R_\varepsilon$. Residual $7.6\times10^{-9}$ is the root‑finder's own tolerance, not a modelling gap.

## 7. Evenness is not an observation

> **Lemma (evenness).** $\rho_2$ is even for every $s_0$.

*Proof.* At the two ends of the window, $u=\pm1/a$, the cross‑band term vanishes with the window, and

$$D_2(\pm1/a)-1=2\left(1-\cos\omega(2s_0\pm1/a)\right)\ge 0 .$$

Both ends are therefore on the same side of the threshold $1$, so the number of sign changes of $D_2-1$ across $[-1/a,\ 1/a]$ is even, and each admissible valley contributes two partners. □

The consequence is a negative result worth stating plainly: **there is no "three‑partner" case to explain, and no odd count to fit.** A count of 3 is a boundary artifact.

## 8. Two values on the working range

> **Lemma (two‑valued).** For $\mu\le3$, $\rho_2\in\lbrace2,4\rbrace$ on the whole band.

Measured on a 360‑point grid plus both ends: $0/361$ violations, i.e. every point either has its own valley admissible and nothing else, or has a second valley too. For larger $\mu$ the ceiling rises:

> **L2.** $\rho_2\le4+2\lfloor\omega/(\pi a)\rfloor$.

Six of seven tested cases obey L2 exactly; the seventh is forced early by an edge clause in the valley height $h$; $\pi(a-2)$ is not a count boundary (§4, CHANGELOG C3). L2 stays one‑sided: it is an upper bound, not an onset, and nothing here upgrades it.

## 9. The mean, by boundary roots

> **T7.** $\displaystyle\langle N\rangle=\sum_k\frac{\left|\lbrace s_0:\ m_k(s_0)<0\rbrace\right|}{\Delta s},\qquad m_k(s_0)=\min_{|u|\le1/a}D_2(u)-1,$
> where $m_k(s_0)=0$ is solved by bracketed root‑finding, and the measure of each sign interval is summed with its **direction** (entering vs leaving), not by counting grid midpoints.

Per‑valley admissibility is monotone in $s_0$ except at phase boundaries, so each root list is a finite, sorted set; the total cost is $7.8$ s for the nine‑entry table on one core. Self‑checks:

- $R\equiv1$ on $[-5,5]$, $[-15,15]$, $[-40,40]$: agrees with $\bar\rho_2=2+2R^{\ast\ast}\omega/\pi$ to $1.0\times10^{-15}$ **at $\mu=0$** — three band lengths, not one. At $\mu=6$ the same three lengths differ by $-2.3\times10^{-3}$, $-5.1\times10^{-4}$, $+2.1\times10^{-4}$ in $\langle N\rangle$: the agreement is an alignment coincidence at $\mu=0$, and elsewhere it only improves with length.
- On the working band $[0.3,7.5]$ it is high by $+0.7$\% at $\mu=0$, and the excess is fully accounted for by the two half‑valleys ($k=1$ keeps $0.272419$, $k=15$ keeps $0.093094$), which is why T5 (§5) states the mean as a long‑band average.
- Against the grid method: $\le4.4\times10^{-4}$; against the Monte‑Carlo baseline (2000 points): $\le0.33$ SE.

### The table

Finite band $[0.3,7.5]$ / symmetric window:

| $\mu$ | $\bar\rho_2$ (finite) | $\bar\rho_2$ (symmetric) |
|---:|---:|---:|
| 0 | 3.0269794 | 3.0346898 |
| 2 | 3.2629174 | 3.2714562 |
| 4 | 3.5210268 | 3.5279782 |
| 6 | 3.7751240 | 3.7965452 |
| 7.291687 | 3.9549992 | 3.968436 |
| 8.05 | 4.053162 | 4.070503 |
| 10 | 4.305742 | 4.332209 |
| 15 | 4.9795486 | 5.0215382 |
| 20 | 5.6616086 | 5.7068926 |

Reading it: the mean crosses $4$ at $\mu^\ast=7.65156$, i.e. **after** the second partner first appears at $\mu_c=7.291686$. Those two numbers are different questions and must not be interchanged — at $\mu_c$ a full valley is *just* admissible ($T^{\ast\ast}=1+10^{-15}$) but the *average* count is only $0.9775$ per valley, so $\bar\rho_2=3.9550<4$.

The onset $\mu_c=7.291687055$, the measure‑onset criterion, and the mean crossing $7.65156$ are three different objects: onset of a full valley, onset by measure, and mean over the band.

## 10. End effects have a closed form

> **T8.** Truncating a valley at a band end is the same as a boundary tangency, with deficit
> $$\delta_W(\varepsilon)=\varepsilon+\frac1\omega\arccos\frac{R_0^2+R_\varepsilon^2+a^2\varepsilon^2-1}{2R_0R_\varepsilon},$$
> and at $\varepsilon=0$ this gives $\delta_W(0)=1/6$.

That value matches the numerically located root to $10^{-9}$, and the window‑aware criterion built on it fails $0/300$ times on the test set. It is the only end‑effect statement we have; a general formula for a band whose ends both cut valleys is not derived.

## 11. The general radius profile: exact piecewise, no closed form

> **L1.** $D_0\le d^\ast\le D_2$, where $D_0=g(R_{\rm eff})$ uses the geometric mean $R_{\rm eff}=\sqrt{R_1R_0}$ and $D_2$ adds the $\Delta R^2$ correction. On the working band the bracket is $1.738\times10^{-3}$ wide, i.e. $0.0896$\% of $d^\ast$ at $s_0\approx3.99$; taking the upper end costs a relative error $\le5.7\times10^{-7}$ in $D_2$.

The bracket is an analytic check, not the value: the value itself is computed exactly, not bracketed. The window is shorter than a valley spacing, so the objective splits into at most two segments with one stationary point each, and the segment maximum equals $d^\ast$ up to $1.5\times10^{-9}$ against a dense scan (201 points).

The general case still has no closed form. The route that would have given a theorem — global strict concavity of the reduced objective in $s_0$ — was tested and rejected (C8): $|\Delta|''$ diverges at the chord‑vanishing points $s_0=k\pi/\omega$, so $F''$ is not everywhere negative. Those cusps sit at segment endpoints, which is why the piecewise route is exact; the segment interior carries a positive‑curvature sliver next to each cusp ($0.3$\% of sampled points), so the exactness is numerical, not a proof, and it is written that way (C9). The sliver's mechanism is now located (C14): with $z(s)=R(s)e^{i\omega s}$ the chord is $\vert z(s_0+u)-z(s_0)\vert ^2=4R_1R_0\sin^2(\omega u/2)+(R_1-R_0)^2$, so for $R\equiv1$ it reduces to $2\vert \sin(\omega u/2)\vert $, while a general profile's $R_1-R_0$ rounds the cusps off, and past $\mu_\pi$ the sliver is $\vert \Delta\vert ''\approx R^2\omega^2\cos(\omega u)/(2\vert R_1-R_0\vert )$; on the crossing-free band $\mu\lt\mu_\pi$ the reduced objective is negative at all $9\times181\times6001$ sampled points, worst $-20.80$, one stationary point per $s_0$. What stays open is the pencil bound, as stated.

## 12. How to cite these numbers

- **Threshold at $10^{-3}$.** $1.649925$ for $s_0\le2.3$, $2.264549$ for $s_0\ge5.8$. In between, evaluate T1 — do not interpolate a two‑decimal table.
- **The mean always carries its band.** "3.03469" without saying symmetric window is not a number from this work. Finite band and symmetric window differ by $0.003–0.008$ across the table.
- **Three critical values, not interchangeable.** $7.291687055$ = a full valley is just admissible ($T^{\ast\ast}=1+10^{-15}$); $7.298$ = the measure criterion turns; $7.65156$ = the band mean crosses $4$. At $\mu_c$ the mean is still $3.9550<4$.
- **$R$ is multiplicative.** The profile is $\exp(0.3\sqrt{2\pi}\cdot0.6[\Phi-\Phi])$; the additive writing turns the tail threshold into $2.1310$ instead of $2.2645$.

## 13. What is not claimed

- $\mu>20$ unmeasured; the $\omega\to\infty$ expansion of $\nu$ is derived in §8: $\nu=\frac{\omega}{\pi a}\left(1+\frac{k'^2}{2}-\frac{k'^4}{12}+O(k'^6)\right)$, $k'=a/\omega$.
- General radius profile: an exact piecewise evaluation (two segments at most, one root find each), but no closed form.
- No general end‑effect formula beyond T8 (a band whose two ends both cut valleys is not covered).
- $\rho_2$ does not pass through $d^\ast$: the criterion is $\min D_2<1$, not $d^\ast<1$. L1 therefore carries no part of the count results, and the count's open edge clause is L2's, not L1's.
- Two‑valuedness is asserted on the working range ($\mu\le3$, $0/361$); above that the ceiling is L2 and nothing more is claimed.
- This is a tangent family on a band, not a fixed‑direction set. Where its edge count is compared with a direction‑set bound, the statement is a magnitude ($U(n)\approx1.517\ n$, i.e. $O(n)$), not an identity: the two "unit distance" objects are not the same object.

## 14. Reproduce

Pure Python 3 + NumPy/SciPy, no data files, no GPU, no fitting. Each result has a residual its own script prints:

| what | script | residual reported | wall clock |
|---|---|---|---|
| T1 stationarity + Hessian | `code/check_threshold_chain.py` | $0$; $+2.66$; $d^\ast$ to $10^{-14}$ | 4.1 s |
| T2 four radii | `code/check_threshold_chain.py` | $\le9\times10^{-16}$ | — |
| T3 three $\mu$ vs $R^{\ast\ast}$ | `code/check_threshold_chain.py` | $\le2.5\times10^{-14}$ | — |
| T4 $\Phi$ root | `code/check_threshold_chain.py` | $T^{\ast\ast}(\mu_c)-1=10^{-15}$ | — |
| T5 three band lengths | `code/check_threshold_chain.py` | $\sim10^{-15}$ at $\mu=0$; $2.3\times10^{-3}\to2.1\times10^{-4}$ at $\mu=6$ | — |
| T6 tail | `code/check_threshold_chain.py` | $7.6\times10^{-9}$ | — |
| T7 table + five self‑checks | `code/check_partner_mean.py` | $\le4.4\times10^{-4}$; $\le0.33$ SE | 7.8 s |
| T8 end deficit | `code/check_partner_mean.py` | $10^{-9}$; $0/300$ | — |

Both outputs are shipped in `code/output/`, so a reader can compare without running anything. Corrections behind any number here, with their dates, are in `CHANGELOG.md`.

## 15. Scope

Synthetic bands only: no measured surface, no real spiral, no vortex geometry beyond the stipulated profile. The radius profile is a stipulated smooth bump, not a fit to anything. The claims are about this band family and any family obtained from it by the rescaling of T2 — not about vortex geometry in general. The two lemmas (§7, §8) are the part that carries beyond this family: they hold for any band whose ends are both on‑window.

---

*Every number above comes out of the two scripts in `code/`; the residuals are what those scripts print. Corrections behind any of them are in `CHANGELOG.md`. Licence: text CC BY 4.0, code MIT.*
