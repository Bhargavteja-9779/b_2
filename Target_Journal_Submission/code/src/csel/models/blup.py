"""Kernel BLUP (GBLUP) with REML variance components and prediction-error variance (PEV).

Model:  y = 1*mu + g + e,  g ~ N(0, sg2 * K),  e ~ N(0, se2 * I),  delta = se2 / sg2.
With K_tt = U diag(lam) U' (one eigendecomposition) everything below is O(n^2) after the O(n^3) eigh:
  * REML profile likelihood over delta (intercept as the only fixed effect)
  * BLUP  g_s_hat = K_st (K_tt + delta I)^-1 (y - mu)
  * PEV   Var(g_s - g_s_hat) = sg2 * (K_ss - K_st (K_tt + delta I)^-1 K_ts)       [variance components treated as known]
  * reliability r2_s = 1 - PEV_s / (sg2 * K_ss)   (the usual GEBV reliability)
  * exact leave-one-out residuals  (y_i - yhat_-i) = alpha_i / [(K_tt + delta I)^-1]_ii   (Gaussian-process identity)
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar


@dataclass
class KernelBLUP:
    lam: np.ndarray | None = None
    U: np.ndarray | None = None
    mu: float = 0.0
    sg2: float = 1.0
    se2: float = 1.0
    delta: float = 1.0
    alpha: np.ndarray | None = None
    w: np.ndarray | None = None

    # ------------------------------------------------------------------ fitting
    def fit(self, K_tt: np.ndarray, y: np.ndarray) -> "KernelBLUP":
        n = len(y)
        lam, U = eigh(K_tt)
        lam = np.clip(lam, 0.0, None)
        a = U.T @ np.ones(n)
        b = U.T @ y

        def parts(logd: float):
            d = np.exp(logd)
            w = 1.0 / (lam + d)
            sa = float(np.sum(a * a * w))
            mu = float(np.sum(a * b * w) / sa)
            r = b - mu * a
            q = float(np.sum(r * r * w))
            return d, w, sa, mu, r, q

        def nll(logd: float) -> float:        # restricted negative log-likelihood (up to a constant)
            d, w, sa, mu, r, q = parts(logd)
            sg2 = q / (n - 1)
            return 0.5 * ((n - 1) * np.log(sg2) + np.sum(np.log(lam + d)) + np.log(sa))

        grid = np.linspace(-9, 9, 37)
        vals = [nll(g) for g in grid]
        j = int(np.argmin(vals))
        lo, hi = grid[max(j - 1, 0)], grid[min(j + 1, len(grid) - 1)]
        res = minimize_scalar(nll, bounds=(lo, hi), method="bounded", options={"xatol": 1e-6})
        logd = res.x if res.fun <= vals[j] else grid[j]
        d, w, sa, mu, r, q = parts(logd)
        self.lam, self.U, self.w = lam, U, w
        self.mu, self.delta = mu, d
        self.sg2 = q / (n - 1)
        self.se2 = d * self.sg2
        self.alpha = U @ (w * r)              # (K + dI)^-1 (y - mu 1)
        return self

    # --------------------------------------------------------------- prediction
    def predict(self, K_st: np.ndarray) -> np.ndarray:
        return self.mu + K_st @ self.alpha

    def pev(self, K_st: np.ndarray, k_ss_diag: np.ndarray) -> np.ndarray:
        B = K_st @ self.U
        return np.maximum(self.sg2 * (k_ss_diag - np.sum(B * B * self.w, axis=1)), 1e-12 * self.sg2)

    def reliability(self, pev: np.ndarray, k_ss_diag: np.ndarray) -> np.ndarray:
        return np.clip(1.0 - pev / (self.sg2 * k_ss_diag), 0.0, 1.0)

    def predictive_sd(self, pev: np.ndarray) -> np.ndarray:
        """SD of a *new phenotype*: sqrt(se2 + PEV)."""
        return np.sqrt(self.se2 + pev)

    def loo_residuals(self, y: np.ndarray) -> np.ndarray:
        """Exact leave-one-out residuals (fixed variance components and mean)."""
        diag_inv = np.sum(self.U * self.U * self.w[None, :], axis=1)
        return self.alpha / diag_inv
