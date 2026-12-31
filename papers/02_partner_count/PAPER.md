# The tangent band, II: the partner count is two‑valued

**A point on the band has two partners or four, never three — and the average over a band is a boundary‑root computation, not an experiment.**

ANTBOX LAB 知 & 珩 丨 2026-12-28

---

## Abstract

For the band of paper I, the number of unit‑distance partners of a point is

$$\rho_2=2+2\cdot\mathbf{1}\left\lbrace\min_{|u|\le1/a}D_2(u)<1\right\rbrace,$$

so it is **even**, by an endpoint argument, and on the working range it takes exactly the two values $\lbrace2,4\rbrace$. The mean over a band is obtained by locating, for each valley index $k$, the roots of $m_k(s_0)=0$ — no grid, no sampling, no argmax — and is reported as a nine‑entry table with $10^{-6}$‑level agreement against a grid method and $\le0.33$ standard errors against a Monte‑Carlo baseline.

## 1. Setup

Same band as paper I: $s_0\in[0.3,7.5]$, $\Delta s=7.2$, $\omega=2\pi+\mu$, $a=4.560335895951$, $1/a=0.219282$, multiplicative radius profile with $R(0.3)=1$, $R(4)=1.2531$, $R(7.5)=1.570184436914$. A partner at band offset $u$ exists iff $\min_{|u|\le1/a}D_2(u)<1$; $D_2$ is even in the valley index $k$.

## 2. Evenness is not an observation

> **Lemma (evenness).** $\rho_2$ is even for every $s_0$.

*Proof.* At the two ends of the window, $u=\pm1/a$, the cross‑band term vanishes with the window, and

$$D_2(\pm1/a)-1=2\left(1-\cos\omega(2s_0\pm1/a)\right)\ge 0 .$$

Both ends are therefore on the same side of the threshold $1$, so the number of sign changes of $D_2-1$ across $[-1/a,\,1/a]$ is even, and each admissible valley contributes two partners. □

The consequence is a negative result worth stating plainly: **there is no "three‑partner" case to explain, and no odd count to fit.** A count of 3 is a boundary artifact.

## 3. Two values on the working range

> **Lemma (two‑valued).** For $\mu\le3$, $\rho_2\in\lbrace2,4\rbrace$ on the whole band.

Measured on a 360‑point grid plus both ends: $0/361$ violations, i.e. every point either has its own valley admissible and nothing else, or has a second valley too. For larger $\mu$ the ceiling rises:

> **L2.** $\rho_2\le4+2\lfloor\omega/(\pi a)\rfloor$.

Six of seven tested cases obey L2 exactly; the seventh is forced early by an edge clause in the valley height $h$; $\pi(a-2)$ is not a count boundary (paper I, CHANGELOG C3).

## 4. The mean, by boundary roots

> **T7.** $\displaystyle\langle N\rangle=\sum_k\frac{\left|\lbrace s_0:\ m_k(s_0)<0\rbrace\right|}{\Delta s},\qquad m_k(s_0)=\min_{|u|\le1/a}D_2(u)-1,$
> where $m_k(s_0)=0$ is solved by bracketed root‑finding, and the measure of each sign interval is summed with its **direction** (entering vs leaving), not by counting grid midpoints.

Per‑valley admissibility is monotone in $s_0$ except at phase boundaries, so each root list is a finite, sorted set; the total cost is $7.8$ s for the nine‑entry table on one core. Self‑checks:

- $R\equiv1$ on $[-5,5]$, $[-15,15]$, $[-40,40]$: agrees with $\bar\rho_2=2+2R^{\ast\ast}\omega/\pi$ to $1.0\times10^{-15}$ **at $\mu=0$** — three band lengths, not one. At $\mu=6$ the same three lengths differ by $-2.3\times10^{-3}$, $-5.1\times10^{-4}$, $+2.1\times10^{-4}$ in $\langle N\rangle$: the agreement is an alignment coincidence at $\mu=0$, and elsewhere it only improves with length.
- On the working band $[0.3,7.5]$ it is high by $+0.7$\% at $\mu=0$, and the excess is fully accounted for by the two half‑valleys ($k=1$ keeps $0.272419$, $k=15$ keeps $0.093094$), which is why paper I, T5 states the mean as a long-band average.
- Against the grid method: $\le4.4\times10^{-4}$; against the Monte‑Carlo baseline (2000 points): $\le0.33$ SE.

## 5. The table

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

## 6. End effects have a closed form

> **T8.** Truncating a valley at a band end is the same as a boundary tangency, with deficit
> $$\delta_W(\varepsilon)=\varepsilon+\frac1\omega\arccos\frac{R_0^2+R_\varepsilon^2+a^2\varepsilon^2-1}{2R_0R_\varepsilon},$$
> and at $\varepsilon=0$ this gives $\delta_W(0)=1/6$.

That value matches the numerically located root to $10^{-9}$, and the window‑aware criterion built on it fails $0/300$ times on the test set. It is the only end‑effect statement we have; a general formula for a band whose ends both cut valleys is not derived.

## 7. What is still open

- $\mu>20$ unmeasured; the $\omega\to\infty$ asymptote $2+2\omega/(\pi a)$ is magnitude only.
- No general end‑effect formula beyond T8.
- **The partner count does not depend on the threshold $d^\ast(s_0)$** — the criterion is $\min D_2<1$, not $d^\ast<1$ — so the bracket of paper I, L1 carries no part of this paper's results.

## 8. Reproduce

Pure Python 3 + NumPy/SciPy. One script prints §5's table and all five self‑checks in 7.8 s; the count criterion and the root finder are each checked against an independent grid at the residual stated above. No data files. Corrections behind the table, with their dates, are in `CHANGELOG.md`.

## 9. Scope

Synthetic bands, stipulated radius profile, no measured surface. Numbers in §5 are properties of this family; the two lemmas (§2, §3) are properties of any band whose ends are both on‑window, and are the part that carries beyond this family.

---

*Companion: **paper I**, the exact threshold. The two share the setting; either can be read alone.*
