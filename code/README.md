# code

Two short check scripts. They do not *produce* the papers' constants — those come from the closed forms — they **recompute each reported number from its definition and print the residual against the value printed in the paper**. Every line of output has a reference value next to it, so a reader can see the agreement (or its absence) without trusting the prose.

```bash
python3 check_threshold_chain.py    # paper I: T1, T2, T3, T5, T8   (~4 s)
python3 check_partner_mean.py       # paper II: nine-entry table, mu*, ledger   (~9 s)
```

Each writes a copy of its output to `output/` (`threshold_chain.txt`, `partner_mean.txt`); the text shipped there is exactly what the two runs printed.

## What each one checks

`check_threshold_chain.py` — paper I

- **T1** the closed-form threshold at $R\equiv1$ against $d^\ast=1.649924750458$, and the stationarity residual $|F'|$ from a numerical derivative.
- **T2** the constant-amplitude rescaling at four radii $R_b=1,\ 1.2531,\ 1.5702,\ 2$ against the paper's four thresholds.
- **T3** the operational form of $R^{\ast\ast}$: one valley's on-measure must equal the closed-form value. (The tempting $G(c)=0$ criterion is polluted by the $u=0$ self-root and is not used.)
- **T5** band length at $\mu=0$ and $\mu=6$: the $10^{-15}$ agreement is a $\mu=0$ statement only; at $\mu>0$ the residual decays with band length and does not vanish ($-2.3\times10^{-3},\ -5.1\times10^{-4},\ +2.1\times10^{-4}$ for $[-5,5],[-15,15],[-40,40]$). The finite band $[0.3,7.5]$ sits $+3.8\times10^{-3}$ high at $\mu=0$.
- **T8** the end truncation at $\varepsilon=0$: $\arccos(1/2)/\omega$ against $1/6$.

`check_partner_mean.py` — paper II

- **[A]** the nine-entry table, finite band $[0.3,7.5]$ and symmetric window, each $\bar\rho_2=2+2\langle N\rangle$ next to its paper value.
- **[B]** $\mu^\ast$ where $\langle N\rangle$ crosses $1$ (finite band), by bisection — it returns $7.65156$, the paper's value; $\mu_c=7.291687$ is a different number (onset of one *full* valley).
- **[C]** the $\mu=0$ ledger: $\langle N\rangle$ in both windows, the number of open valleys, the per-valley measures, and the band-end truncation that keeps the finite-band figure $0.5134897$ below the long-band $R^{\ast\ast}\omega/\pi=0.544839$.

Method: no grid search over the count. The on-set of valley $k$ is located as the roots of $m_k(s_0)=0$ (`brentq`), and only the bracketing sample grid is used — so the residuals above are root-finder accuracy, not discretisation error.

Dependencies: `numpy`, `scipy`. No data files, no parameters to set.
