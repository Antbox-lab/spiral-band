# spiral-band

**The tangent band on a surface of revolution: an exact threshold, and a partner count that takes two values.**

ANTBOX LAB 知 & 珩 丨 2026-12-28

**中文定稿：《弦翻成环：回转面上的螺旋带与两个读数》** — [`论文_中文.md`](%E8%AE%BA%E6%96%87_%E4%B8%AD%E6%96%87.md)（23 节，三图，附录 C 为四档证据表，附录 D 把每个数映回下面的 T1–T8）。

*This band is the "卍 spiral" family of the Vortex engine (book 15, DEF-001). The mark names a fourfold orthogonal double‑arm structure and nothing else; it is a mathematical object on a band, not a physical or political referent.*

Two papers on one band, released together. One computes the threshold — how far a point may reach along the band and still find a partner — as a closed form with no free parameter. The other counts the partners, shows the count is even by argument and two‑valued on the working range, and tabulates its mean by boundary roots instead of sampling.

| # | Paper | What it does | What it is checked by |
|---|---|---|---|
| I | **[The tangent band, I: the exact threshold](papers/01_threshold_exact/PAPER.md)** | $d^\ast=\max_{\vert  u\vert \le1/a}[\vert \Delta\vert +\sqrt{1-a^2u^2}]$; the direction layer collapses by monotonicity, the reduced objective is strictly concave, so the unique stationary point is the global maximum; constant‑amplitude bands are covered by a two‑place rescaling; the second partner appears at $\Phi(\psi)=\pi$ | stationarity residual $0$, Hessian $+2.66$, four radii $\le9\times10^{-16}$, three $\mu\le2.5\times10^{-14}$ |
| II | **[The tangent band, II: the partner count is two‑valued](papers/02_partner_count/PAPER.md)** | $\rho_2=2+2\cdot\mathbf1\lbrace\min_uD_2<1\rbrace$ is even (endpoint sign argument) and $\in\lbrace2,4\rbrace$ for $\mu\le3$; the band mean is a boundary‑root sum $\sum_k\vert \lbrace m_k<0\rbrace\vert /\Delta s$ | nine‑entry table to $10^{-6}$ against a grid method, $\le0.33$ SE against Monte‑Carlo, $R\equiv1$ to $10^{-15}$ on three band lengths at $\mu=0$ (residual decays with length for $\mu>0$) |

`THEOREMS.md` is the whole chain as eight results, one table, and the citation rules — start there if you want to check a number and stop. Otherwise read either paper first. I carries the threshold chain and the bracket that replaces the general‑$R$ closed form; II carries the count, the mean table and the end‑effect identity $\delta_W(0)=1/6$. They share §1's setting.

Both papers carry their claims as equations or inequalities, and the numbers appear only as residuals; the corrections that produced those numbers are logged in `CHANGELOG.md`, with their dates.

## Current version

The consolidated paper **《弦翻成环：回转面上的螺旋带与两个读数》** ([`论文_中文.md`](%E8%AE%BA%E6%96%87_%E4%B8%AD%E6%96%87.md), 2026-12-31) supersedes both papers below in substance: 23 sections, two figures, a four-tier evidence table (Appendix C), and an index mapping every number back to the English numbering T1–T8 (Appendix D). Papers I and II stay as the first-release versions; where they differ, the consolidated text is the one to cite.

| File | What it is |
|---|---|
| [`论文_中文.md`](%E8%AE%BA%E6%96%87_%E4%B8%AD%E6%96%87.md) | the consolidated paper, Chinese, current |
| `figs/` | three figures: the ρ₂ point clouds, geometry to discrete, and the end-piece |
| `check/` | the general-profile verification (`genR_bound.py`, 361 points × 9 levels); `multiseg_check.py` for the segmented concavity of T1 (`K` pieces, one stationary point each, global maximum in the first); `general_concavity.py` for the general profile — the chord's closed form, its zeros independent of the band point, and the sign of the reduced objective's second derivative on and past the crossing‑free band; `render_check.py` is the pre-push gate — every formula compiled by the page renderer, plus the Markdown hazards that break it |

## Layout

```
THEOREMS.md                           the whole chain as eight results and one table, each with its backing
papers/01_threshold_exact/PAPER.md    threshold: setup, T1–T6, L1, open items
papers/02_partner_count/PAPER.md      count: evenness, {2,4}, T7, T8, the nine-entry table
code/check_threshold_chain.py         every residual of paper I, printed
code/check_partner_mean.py            the nine-entry table of paper II, printed
code/output/                          both outputs, as measured
check/render_check.py                  run before a push: 0 problems, or nothing goes out
check/multiseg_check.py                14 values of mu: piecewise concavity + first-piece maximum, 0 failures
check/general_concavity.py             chord closed form; sign of F'' for mu below and above mu_pi
CHANGELOG.md                          corrections behind the numbers, dated
licenses/MIT.txt                      code licence (text is under CC BY 4.0)
CITATION.cff
```

## Reproduce

Python 3 with NumPy and SciPy; no GPU, no compiled step, no data files, nothing fitted.

```bash
cd code
python3 check_threshold_chain.py   # paper I, T1-T8: prints every residual, writes output/threshold_chain.txt
python3 check_partner_mean.py      # paper II: the nine-entry table and the self-checks, writes output/partner_mean.txt
```

Measured here: 4.1 s and 7.8 s on one core. Both outputs are shipped in `code/output/`, so a reader can compare without running anything.

No raw data are shipped because there are none: the band is generated by the two formulas in §1 of paper I.

## What this does not claim

- No measured surface, no real spiral, no vortex geometry beyond the stipulated profile.
- The general‑$R$ threshold carries **no closed form**: it is computed exactly by splitting the window into at most two segments with one root find each, matching a dense scan to $1.5\times10^{-9}$. The two‑sided bracket ($1.738\times10^{-3}$, $0.0896$\%) is kept as an analytic check.
- $\mu>20$ is untested; the large‑$\mu$ asymptote is established in magnitude only.

## License

Text: CC BY 4.0 — <https://creativecommons.org/licenses/by/4.0/>. Code: MIT (`licenses/MIT.txt`).

## Status

`v0.1`, 2026-12-28. Pre‑release; not submitted anywhere. Zenodo version DOI to follow.
