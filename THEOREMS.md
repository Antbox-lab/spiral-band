# Eight results and one table — each with its backing

**ANTBOX LAB 知 & 珩 丨 2026-12-28**

This is not a third paper. It is papers I and II in table form: every claim, the residual that comes with it, and the section that proves it — so the whole chain can be checked from one page without reading either paper end to end. Of the eight, **two (T1, T6) carry a pencil proof; the other six are closed forms with a residual reproducible from `code/`** — the grading is spelled out in §1.1 and is not a claim of eight theorems.

## 1. What is claimed

| | Statement | Residual | Proved in |
|---|---|---|---|
| **T1** | $d^\ast=\max_{\vert  u\vert \le1/a}\left[\vert \Delta(u;s_0)\vert +\sqrt{1-a^2u^2}\right]$; the direction layer collapses by monotonicity, the reduced objective is piecewise strictly concave (cusps of $\vert \sin\vert$ at $u=-2k\pi/\omega$), and the stationary point of the piece adjacent to $u=0$ is the global maximum, for every $\omega$ | stationarity $0$; $d^\ast$ vs an independent root‑finder $-7.5\times10^{-14}$; Hessian min. eigenvalue $+2.66$ | I §2 |
| **T2** | $d^\ast(R_b)=R_b\ \delta^\ast\left(k'=a/(\omega R_b),\ 1/R_b^2\right)$ — the substitution in **both** arguments at once | $\le9\times10^{-16}$ across four radii | I §3 |
| **T3** | with $K=\omega^2/a^2$, $z=\cos\psi$: $K(1-z^2)=2z-1$, $z=\frac{\sqrt{K^2+K+1}-1}{K}$, $R^{\ast\ast}=\frac{\omega\sqrt{1-z^2}}{a^2}+\frac{\arccos z}{\omega}$ | a valley's on‑measure $=R^{\ast\ast}$: $+1.7\times10^{-16}$ ($\mu{=}0$), $+2.5\times10^{-14}$ ($\mu{=}6$), $+9.6\times10^{-15}$ ($\mu{=}20$) | I §4 |
| **T4** | $\Phi(\psi)=\frac{2\cos\psi-1}{\sin\psi}+\psi=\pi$ has a unique root $\psi^\ast=0.323641272$; the second partner first appears at $\mu_c=7.291687055$; $\psi^\ast>\psi_\rho=0.323494145$ gives $K^\ast<\pi^2-1$, $\delta=0.0087042$ | $T^{\ast\ast}(\omega_c)=1+10^{-15}$ | I §4 |
| **T5** | for $R\equiv1$ on a **long** band, $\bar\rho_2=2+2R^{\ast\ast}\omega/\pi$ | $[-5,5]$/$[-15,15]$/$[-40,40]$ agree to $\le3.4\times10^{-14}$ at $\mu{=}0$; at $\mu{=}6$ the residuals $-2.3\times10^{-3}/-5.1\times10^{-4}/+2.1\times10^{-4}$ decay with length and do not vanish | I §5 |
| **T6** | when the radius stops changing ($R_0=R_\varepsilon$), $D_2$ is term‑by‑term identical, so $d^\ast_{\rm tail}=2.264548570$ is an identity, not an approximation | $7.6\times10^{-9}$, the root‑finder's own tolerance | I §6 |
| **T7** | $\displaystyle\langle N\rangle=\sum_k\frac{\left\vert \lbrace s_0:\ m_k(s_0)<0\rbrace\right\vert }{\Delta s}$, $m_k(s_0)=\min_{\vert  u\vert \le1/a}D_2(u)-1$ — boundary roots, no grid, no sampling, no argmax | nine‑entry table; vs a grid method $\le4.4\times10^{-4}$; vs Monte‑Carlo $\le0.33$ SE; vs T5 $10^{-15}$ at $\mu{=}0$ | II §4 |
| **T8** | $\delta_W(\varepsilon)=\varepsilon+\frac1\omega\arccos\frac{R_0^2+R_\varepsilon^2+a^2\varepsilon^2-1}{2R_0R_\varepsilon}$, and $\delta_W(0)=1/6$ | matches the located root to $10^{-9}$; window‑aware criterion $0/300$ | II §6 |

### 1.1 Proved, checked, or corrected — and at what strength

The rows above carry three different kinds of backing, and they are not interchangeable. **Pencil**: a proof that holds for every admissible parameter. **Numerical**: a closed form plus a residual a reader can reproduce from `code/`. **Binding**: the value in the table was rewritten after the entry named in `CHANGELOG.md` was found wrong. A row may carry more than one, and the strength is the weakest one that applies.

| | Backing | Corrections behind the printed value | Terminal state |
|---|---|---|---|
| **T1** | pencil — direction layer collapsed by monotonicity, and the reduced objective over $u$ at fixed $s_0$ is piecewise strictly concave, its global maximum in the piece adjacent to $u=0$; numerical — stationarity $0$, $-7.5\times10^{-14}$ against an independent root‑finder, Hessian min. eigenvalue $+2.66$ | none. C8 tested a *different* convexity — global strict concavity in $s_0$ — and rejected it; T1's concavity is over $u$ at fixed $s_0$, and is unaffected | closed |
| **T2** | numerical only — a substitution identity, residual $\le9\times10^{-16}$ across four radii | C4: 1.9109 / 2.2553 / 2.7573 were direction‑pinned lower bounds, not thresholds | closed |
| **T3** | numerical — $+1.7\times10^{-16}$ ($\mu{=}0$), $+2.5\times10^{-14}$ ($\mu{=}6$), $+9.6\times10^{-15}$ ($\mu{=}20$) | E1: the constant was written $K=R^{\ast\ast}\omega$, which made the two definitions close on each other; corrected to $K=\omega^2/a^2$ | closed |
| **T4** | numerical — unique root, $T^{\ast\ast}(\omega_c)=1+10^{-15}$ | C3: $\mu_c=\pi(a-2)=8.0435$ was a false boundary; $7.291687055$ is the true one | closed |
| **T5** | numerical, and at $\mu>0$ the agreement is a decay with length, not an identity | C7, E2, E3: "strict upper bound" and "identity on three lengths" were both retracted — at $\mu=0$ the agreement is a band‑end alignment | closed **as a length‑decay statement**; it is not an identity at $\mu>0$ |
| **T6** | pencil — term‑by‑term identity when $R_0=R_\varepsilon$; numerical — $7.6\times10^{-9}$, the solver's own tolerance | C5: $2.2645661696$ was a rounding artefact of a two‑decimal $R_b$ | closed |
| **T7** | numerical — boundary roots, no grid, no sampling, no argmax | D1, D2, D3: the mean was biased low by $0.48$\%–$0.73$\% through decoupled $s_0,u$; the midpoint indicator was off by half a cell per root | closed on its own terms; it inherits L2's edge clause (below) |
| **T8** | numerical — window‑aware criterion, $0/300$, matched to the located root to $10^{-9}$ | D4: endpoint deficit $-0.005032\to-0.007664$ | closed; a band whose two ends both cut valleys is not covered |

"Closed" here does not mean proved. It means the claim is now stated at exactly the strength the evidence supports, and no route is left dangling as *to be upgraded later*.

### 1.2 The gaps, in terminal state

Two different ledgers are needed, and they should not be read into each other. §1.1 grades each claim by the strength of its backing. This ledger grades each **gap** — a place where the chain was once incomplete — by whether it ended. *Closed* here is a statement about this ledger only, not about proof strength: a gap is closed when nothing is left dangling to be upgraded later, at whatever strength the evidence actually supports. There were five. All five are closed: four as they stood, and ① by being reduced to an exact piecewise evaluation rather than to a closed form. The numbering is the one used in the work and does not move.

| Gap | What was missing | Terminal state | Where it ended |
|---|---|---|---|
| **①** | a closed form for $d^\ast(s_0)$ at a general radius profile $R$ | **closed as an exact piecewise evaluation** — no closed form exists and none is claimed; the value is computed exactly: the window $\vert u\vert \le1/a$ ($0.4386$) is shorter than one valley spacing ($\pi/\omega=0.5$), so at most two segments per point, one stationary point per segment, each solved by a one‑dimensional root find to $10^{-15}$, and $1.5\times10^{-9}$ against a dense scan over 201 points. The analytic bracket $D_0\le d^\ast\le D_2$ is kept as a check ($1.738\times10^{-3}$, $0.0896$\%, upper end within $5.7\times10^{-7}$) | L1. The route to a theorem — global strict concavity of the reduced objective in $s_0$ — was tested and rejected (C8): $\vert \Delta\vert ''$ diverges at the chord‑vanishing points $s_0=k\pi/\omega$. Those cusps are pinned to segment endpoints, which is what makes the piecewise route exact; a positive‑curvature sliver next to the cusp ($0.3$\% of sampled points) means this is certified numerically, not proved (C9) |
| **②** | a band whose ends cut through valleys | **closed** | T8: $\delta_W(\varepsilon)$ closed form, $\delta_W(0)=1/6$, matched to the located root to $10^{-9}$. The two columns of §3 are the two windows, and their difference at $\mu=0$ is the endpoint deficit of D4 |
| **③** | where the second partner first appears, as a criterion | **closed as a bookkeeping rule, not as one number** | The three criticals are now kept apart — $\mu_c=7.291687055$ (a full valley just admissible), the measure criterion, and the mean crossing $4$ at $7.65156$. Per‑point onset oscillates with phase and is not used as a criterion |
| **④** | the value $2.945$ once quoted for $\bar\rho_2$ on one segment | **closed as a sampling fluctuation** | D5: a $400$‑point sample $2.1$ SE below the value on that range, $3.0523\pm0.0091$ |
| **⑤** | the real‑band mean, with band ends cutting valleys | **closed** | the nine‑entry table in §3, computed by T7 — boundary roots, no grid, no sampling; the band‑end effect is carried by the two columns rather than left as an error term |

So the chain no longer carries an open gap of this kind. ① is closed as an evaluation, not as a formula: for general $R$ the value of $d^\ast(s_0)$ is computed exactly, and what remains unavailable is a closed form. L2 is not on this ledger: it is an upper bound that is one‑sided by construction, and nothing here upgrades it to an onset.

## 2. The two lemmas, and what ① became

**L2** — *one‑sided, and it stays one‑sided.* $\rho_2\le4+2\lfloor\omega/(\pi a)\rfloor$. Ignores one edge clause in the valley height, which makes it fire early on 1 of 7 tested cases — so it is an upper bound, not an onset. Nothing in this work upgrades it to an onset.

**L1 — gap ①, terminal state: exact piecewise, no closed form.** $D_0\le d^\ast\le D_2$ stands as an analytic check ($D_0$ from the geometric‑mean radius, $D_2$ carrying the $\Delta R^2$ correction; $1.738\times10^{-3}$ wide at $s_0\approx3.99$, $0.0896$\%; the upper end costs $\le5.7\times10^{-7}$ relative in $D_2$). The value itself is computed, not bracketed: the window is shorter than a valley spacing, so the objective splits into at most two segments with one stationary point each, and the segment maximum equals $d^\ast$ up to $1.5\times10^{-9}$ against a dense scan.

The general case still has no closed form. The route that would have given a theorem — global strict concavity of the reduced objective in $s_0$ — was tested and rejected (C8): $|\Delta|''$ diverges at the chord‑vanishing points $s_0=k\pi/\omega$, so $F''$ is not everywhere negative. Those cusps sit at segment endpoints, which is why the piecewise route is exact; the segment interior carries a positive‑curvature sliver next to each cusp ($0.3$\% of sampled points), so the exactness is numerical, not a proof, and it is written that way. The sliver's mechanism is now located (C14): with $z(s)=R(s)e^{i\omega s}$ the chord is $\vert z(s_0+u)-z(s_0)\vert ^2=4R_1R_0\sin^2(\omega u/2)+(R_1-R_0)^2$, so for $R\equiv1$ it reduces to $2\vert \sin(\omega u/2)\vert $, while a general profile's $R_1-R_0$ rounds the cusps off, and past $\mu_\pi$ the sliver is $\vert \Delta\vert ''\approx R^2\omega^2\cos(\omega u)/(2\vert R_1-R_0\vert )$; on the crossing-free band $\mu\lt\mu_\pi$ the reduced objective is negative at all $9\times181\times6001$ sampled points, worst $-20.80$, one stationary point per $s_0$. What stays open is the pencil bound, as stated.

## 3. The table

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

The method is T7; the table is reproduced by the script in `code/`, not transcribed from notes.

## 4. How to cite these numbers

- **Threshold at $10^{-3}$.** $1.649925$ for $s_0\le2.3$, $2.264549$ for $s_0\ge5.8$. In between, evaluate T1 — do not interpolate a two‑decimal table.
- **The mean always carries its band.** "3.03469" without saying symmetric window is not a number from this work. Finite band and symmetric window differ by $0.003–0.008$ across the table.
- **Three critical values, not interchangeable.** $7.291687055$ = a full valley is just admissible ($T^{\ast\ast}=1+10^{-15}$); $7.298$ = the measure criterion turns; $7.65156$ = the band mean crosses $4$. At $\mu_c$ the mean is still $3.9550<4$.
- **$R$ is multiplicative.** The profile is $\exp(0.3\sqrt{2\pi}\cdot0.6[\Phi-\Phi])$; the additive writing turns the tail threshold into $2.1310$ instead of $2.2645$.

## 5. What is not claimed

- $\mu>20$ unmeasured; the $\omega\to\infty$ expansion of $\nu$ is derived in §8: $\nu=\frac{\omega}{\pi a}\left(1+\frac{k'^2}{2}-\frac{k'^4}{12}+O(k'^6)\right)$, $k'=a/\omega$.
- General radius profile: an exact piecewise evaluation (two segments at most, one root find each), but no closed form.
- No general end‑effect formula beyond T8 (a band whose two ends both cut valleys is not covered).
- $\rho_2$ does not pass through $d^\ast$: the criterion is $\min D_2<1$, not $d^\ast<1$. L1 therefore carries no part of the count results, and the count's open edge clause is L2's, not L1's.
- This is a tangent family on a band, not a fixed‑direction set. Where its edge count is compared with a direction‑set bound, the statement is a magnitude ($U(n)\approx1.517\ n$, i.e. $O(n)$), not an identity: the two "unit distance" objects are not the same object.

---

*Every number above comes out of the two scripts in `code/`; the residuals are what those scripts print. Corrections behind any of them are in `CHANGELOG.md`.*
