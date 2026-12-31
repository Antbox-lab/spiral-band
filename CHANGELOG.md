# CHANGELOG

Corrections behind the numbers in these two papers. The papers print the corrected value and stop there; what was written before, and why it changed, is kept here.

Two conventions: entries are dated and numbered (`C` for paper I, `D` for paper II, `E` for text-level fixes at `v0.1`), and every entry names the statement it replaces so the trail is checkable against `git log`. Nothing in this file is a claim about the band — it is a record of the prose that was wrong about the band.

## 2026-12-28 — paper I

**C1.** "The second channel is running into the second valley" — **void.** At $u=\pm\pi/\omega$ one has $W=9.20$, so $|g|\ge2.86$ would be required, and it is not reachable. There is no second channel to run into.

**C2.** "Region II closed form $g=2R+\sqrt{1-(\pi a/\omega)^2}$ is realised" — **withdrawn.** $\theta^\ast$ always lies in $(0,\pi/2)$, so that branch is never taken.

**C3.** "$\mu_c=\pi(a-2)=8.0435$ bounds the partner count" — **false boundary.** The true critical is $\mu_c=7.291687$ (T4). The literal $8.0435$ is where the window $|u|\le1/a$ first spans one full turn; it does not bound the count (measured: $\mu=7.50$ already reaches count $=2$).

**C4.** "Constant‑amplitude table 1.9109 / 2.2553 / 2.7573" — **direction‑pinned lower bounds**, not thresholds. They are the values with the direction fixed at $A=0$. Correct values: 1.9140525617 / 2.2645485699 / 2.7611826048 (T2).

**C5.** "Rear plateau $=2.2645661696$" — **rounding artefact.** It came from rounding $R_b$ to two decimals; the profile's value is $2.2645486$ (T6).

**C6.** "Valley‑tail band $\delta_0\approx0.01$" and "$\mu=7.75$ stray 4‑counts are exceptional" — **withdrawn.** $T^{\ast\ast}>1$ there, so a second valley is admissible by construction; the 4‑counts are the expected case.

**C7.** "$R\equiv1$ closed form is a strict upper bound", and "$T^{\ast\ast}$ agrees exactly with the 361‑point mean" — **self‑retracted.** The agreement is a band‑end alignment coincidence at $\mu=0$; for $\mu>0$ the residual decays with length and does not vanish. The corrected statement is T5.

**C8.** "Global strict concavity upgrades the general‑$R$ threshold to a theorem" — **tested and rejected.** $|\Delta|''$ diverges at the chord‑vanishing points $s_0=k\pi/\omega$, so $F''$ is not everywhere negative. What survives is the two‑sided bracket (L1), not a theorem for general $R$.

**C9.** "Gap ① stays a bracket" — **superseded.** The bracket $D_0\le d^\ast\le D_2$ is kept only as an analytic check; the value itself is now computed exactly. The window $|u|\le1/a$ ($0.4386$) is shorter than one valley spacing ($\pi/\omega=0.5$), so the objective splits into at most two segments with one stationary point each; each is solved by a one‑dimensional root find to $10^{-15}$, matching a dense $1201$‑point scan to $1.5\times10^{-9}$ over 201 points ($2.5\times10^{-9}$ absolute). The cusps that killed global concavity sit at segment endpoints, which is what makes the split exact. What this is **not**: a closed form (none exists for general $R$) and not a proof — a positive‑curvature sliver next to each cusp covers $0.3$\% of sampled segment interior, so the exactness is numerical. Bracket width re‑measured $1.738\times10^{-3}$ ($0.0896$\% at $s_0\approx3.99$); the earlier $0.0892$\% came from a slightly different $s_0$ grid and is not quoted any more.

**C10.** Naming — the written name is `spiral-band` throughout. The Chinese in‑work name "卍螺旋" stays in book 15 (and in `发布说明.md`, which is the Chinese page); neither paper and neither English front page carries the mark, and `README.md` gains one provenance line saying what it names (a fourfold orthogonal double‑arm structure, nothing else). The release note's title loses its bracket. No file name, directory, or archive name changed, and `C-卍-1` stays the identifier it is in the book.

## 2026-12-31 — paper I

**C11.** "$R^{\ast\ast}a=1+\frac{k'^2}{2}-\frac{5}{64}k'^4+O(k'^6)$" — **quartic coefficient wrong, and the wrong value came from fitting.** The coefficient is $\frac{1}{12}$, and it follows from the closed form: with $u=k'^2$ and $z=-u+\sqrt{1+u+u^2}$, one gets $\sqrt{1-z^2}/k'=1-\frac{u}{2}+\frac{u^2}{4}-\dots$ and $\arccos z/k'=1-\frac{u}{3}+\frac{3u^2}{40}-\dots$, whose sum carries $-\frac{1}{12}$ at $u^2$ and $+\frac{1}{80}$ at $u^3$. The value $\frac{5}{64}$ is the *effective* coefficient on the working range, where it drifts from $-0.0812$ at $k'=0.34$ to $-0.0759$ at $k'=0.73$; that drift is why four-point comparison could not separate them — at $k'=0.043$ the residual of $-\frac{1}{12}$ is $7.8\times10^{-9}$ and of $-\frac{5}{64}$ it is $1.8\times10^{-6}$.

**C12.** "Concavity of T1 survives past $\mu_\pi$" — **false.** $\max_{|u|\le1/a}G''$ crosses zero at $\mu=29.4725$ ($u=-0.19347$); at $\mu=30$ it is $+37.59$ at $u=-0.19371$, and at $\mu=100$, $+5620.9$ at $u=-0.08866$. So $\mu_\pi=22.370$ is sufficient, not necessary: $\mu_\pi\le\mu\le29.4725$ stays concave with no pen proof, and for $\mu\gt\pi(3a-2)=36.70$ the failure is a one-line derivation — at $u=-3\pi/\omega$ one has $\sin=1$ and $G''\ge\frac{\omega^2}{2}-\frac{a^2}{(1-9\pi^2a^2/\omega^2)^{3/2}}\gt0$.

**C12, withdrawn the same day.** The crossing above was measured on $G(u)=-2\sin(\omega u/2)+\sqrt{1-a^2u^2}$. That expression equals the objective only while $\sin(\omega u/2)\le0$ on the whole window, i.e. only for $\mu\le\mu_\pi$; for $\mu\gt\mu_\pi$ the term $2\vert \sin\vert$ changes sign near $u=-1/a$ and $G$ is not the objective any more, so a positive $\max G''$ there says nothing about it. The numbers $-0.19347$, $+37.59$, $+5620.9$ and the crossing point $\mu=29.4725$ are withdrawn. Replaced by C13.

**C13.** "Concavity of the objective needs $\mu\lt\mu_\pi$" — **false: the objective is piecewise strictly concave for every $\mu$.** $\vert \Delta\vert =2\vert \sin(\omega u/2)\vert$ has upward cusps at $u=-2k\pi/\omega$; on each smooth piece $\vert \sin\vert ''=-\vert \sin\vert$, hence
$$F''(u)=-\frac{\omega^2}{2}\left\vert \sin\frac{\omega u}{2}\right\vert -\frac{a^2}{(1-a^2u^2)^{3/2}}\lt0 ,$$
with no restriction on $\omega$. $F'$ changes sign once inside the piece adjacent to $u=0$ (ends $+\infty$, or $\omega+\Lambda$ once the window starts at $-2\pi/\omega$, against $-\omega$), and on every later piece
$$F(u)\le2+\sqrt{1-4a^2\pi^2/\omega^2}\lt2+\sqrt{1-a^2\pi^2/\omega^2}=F(-\pi/\omega)\le F(u^\ast),$$
so the global maximum is that first piece's stationary point for all $\mu$. $\mu_\pi=2\pi(a-1)$ survives only as the piece count $K=\lceil\omega/(2a\pi)\rceil$. Checked by `check/multiseg_check.py`: $14$ values of $\mu$ in $[0,100]$ ($K=1$ up to $\mu=22.37$, $2$ for $25$ through $50$, $3$ at $75$, $4$ at $100$), exactly one interior zero of $F'$ per piece, $F''\lt0$ on a $200$-point interior sample of each piece, first-piece value above the later-piece bound with margin $0.028$, and agreement with a $400001$-point scan to $1.6\times10^{-10}$.

**C14.** "The positive-curvature sliver next to each cusp has no analytic control" (C9) — **mechanism identified; the gap narrows.** The chord has a closed form. With $z(s)=R(s)e^{i\omega s}$,
$$\vert z(s_0+u)-z(s_0)\vert ^2=4R_1R_0\sin^2\frac{\omega u}{2}+(R_1-R_0)^2,\qquad R_1=R(s_0+u),$$
checked against the complex chord to $1.2\times10^{-13}$ ($4$ levels of $\mu$ $\times$ $201$ values of $s_0$ $\times$ $2001$ values of $u$; `check/general_concavity.py`). The $2s_0$ phase drops out because $z(s_0+u)-z(s_0)=e^{i\omega s_0}(R_1e^{i\omega u}-R_0)$. Two consequences. (i) For $R\equiv1$ the expression reduces to $2\vert \sin(\omega u/2)\vert$ — the cusps of C9 — and a general profile's radial difference $R_1-R_0$ rounds them off: $\vert \Delta\vert$ vanishes only at $u=0$, where $R_1=R_0$ and $\sin$ vanish together, independent of $s_0$ — and the two halves of the window in T1 are precisely how that point is cut out. (ii) In the crossing-free band $\mu\lt\mu_\pi=22.370$ (no zero inside the window) the reduced objective is concave at every sampled point — $9$ levels of $\mu$ in $[0,20]$, $181$ values of $s_0$, $6001$ values of $u$, $1086181$ points per level, no positive value, worst $-20.80$ at $u\to0^-$ (the lower limit $-a^2$ of the algebraic term), and exactly one stationary point per $s_0$. Past $\mu_\pi$ the sliver is located: at the zero $\vert \Delta\vert =\vert R_1-R_0\vert$, so
$$\vert \Delta\vert ''\approx\frac{R^2\omega^2\cos(\omega u)}{2\vert R_1-R_0\vert},$$
which is exactly the sliver of C9 — at $\mu=25$, measured $1.30\times10^6$ against $1.10\times10^6$ predicted. At the saturated band end $\vert R_1-R_0\vert$ falls to $10^{-9}$ and the formula overshoots by five orders ($10^{11}$ against $7\times10^6$), so it is a mechanism and a magnitude, not a bound. Still open: a pencil bound $\vert \Delta\vert ''\le0$ on the crossing-free band, and one near the endpoints past $\mu_\pi$.

## 2026-12-28 — paper II

**D1.** "The mean is $3.027123$ / $3.022090$" (two earlier values) — **biased low by $0.48$\% / $0.73$\%.** Cause: $s_0$ and $u$ were decoupled, so the radius was held fixed while the phase swept, and $R$ drifts $O(\pi/\omega\cdot R'/R)\approx0.15$ within one phase period. Replaced by $3.03469$ / $3.02698$.

**D2.** "Midpoint indicator plus a $(r-\text{mid})$ correction" — **wrong by half a cell per root**, $+4\times10^{-3}$ on the mean. Correct form: interval lengths paired with their entering/leaving direction.

**D3.** "At $\mu=20$ the grid is too coarse, so the mean is low by $0.005$–$0.021$" — **false diagnosis.** It was the finite‑window vs symmetric‑window difference: on the same function with $N=1500$ vs $28385$ sampling, the two agree to $4\times10^{-5}$.

**D4.** "The endpoint deficit is $-0.005032$" — corrected to $-0.007664$ ($-0.25$\%).

**D5.** "A 400‑point sample gives $2.945$, so the mean dips there" — **2.1 SE downward fluctuation.** The true value on that range is $3.0523\pm0.0091$, and the share‑of‑roots claim was $+0.033$ where the true difference is $-0.0157$.

## 2026-12-28 — text-level fixes at `v0.1` (before any release)

**E1.** Paper I, T3: the constant was written $K=R^{\ast\ast}\omega$, which makes the two definitions close on each other. Corrected to $K=\omega^2/a^2$, fixed by $\omega$ alone. Check: $R^{\ast\ast}(0)=0.272419374281$ against a single valley's on‑measure, $1.7\times10^{-16}$; $K^\ast=\omega_c^2/a^2=8.860900200914$, digit for digit the $K^\ast$ of T4.

**E2.** Paper I, T5: "$10^{-15}$ on three band lengths" was a $\mu=0$ statement only. At $\mu=6$ the residuals are $-2.3\times10^{-3}$, $-5.1\times10^{-4}$, $+2.1\times10^{-4}$ — decaying in length, not vanishing. Working band $[0.3,7.5]$ sits $+0.7$\% high at $\mu=0$.

**E3.** Paper II, §4: the three‑length agreement with the closed form was stated as a general identity; it holds at $\mu=0$ where band ends align with valley spacing, and elsewhere only improves with length.

**E4.** Runtimes: 6.7 s / 25 s (the long internal scripts) → 4.1 s / 7.8 s (the two shipped check scripts).

**E5.** The retraction lists that used to stand as a section of each paper were moved here on 2026-12-28. The papers now state the corrected value only and carry no "what was withdrawn" section; section numbering was closed up afterwards, so citations in the papers that used to point at §7 of the old numbering point here instead.

**E6.** Paper II, §7: "the open bracket of paper I, L1" → "the bracket of paper I, L1". Gap ① was closed as an exact piecewise computation (C9), so no part of it is open; what remains of the bracket is an analytic check. Two reading fixes in the same paper: a stray non‑English word left in §3 ("six of seven tested cases") and a sentence break left dangling in §4.
