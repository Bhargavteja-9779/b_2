"""Conventional-ML (XGBoost) and deep (MLP) genomic predictors. Hyper-parameters are fixed a priori in the
config (no data-dependent tuning) and early stopping uses an inner validation split of the proper-training set only."""
from __future__ import annotations

import numpy as np


def _inner_split(n: int, frac: float, rng: np.random.Generator):
    perm = rng.permutation(n)
    nv = max(int(round(frac * n)), min(20, n // 4))
    return perm[nv:], perm[:nv]


def fit_predict_xgb(Xtr, ytr, Xevals: list, hp: dict, inner_frac: float, seed: int):
    """XGBoost with the number of trees chosen by 3-fold CV *inside the proper-training set* (no early stopping on a tiny
    validation split, which would unfairly weaken the baseline for small panels)."""
    import xgboost as xgb

    params = dict(max_depth=hp["max_depth"], eta=hp["learning_rate"], subsample=hp["subsample"],
                  colsample_bytree=hp["colsample_bytree"], tree_method="hist", nthread=1, seed=seed,
                  objective="reg:squarederror", verbosity=0)
    dtr = xgb.DMatrix(Xtr, label=ytr)
    cv = xgb.cv(params, dtr, num_boost_round=hp["n_estimators"], nfold=3, early_stopping_rounds=hp["early_stopping_rounds"],
                seed=seed, shuffle=True, stratified=False, verbose_eval=False)
    best = max(int(len(cv)), 1)
    booster = xgb.train(params, dtr, num_boost_round=best)
    return [booster.predict(xgb.DMatrix(X)) for X in Xevals], {"best_iter": best}


def fit_predict_mlp(Xtr, ytr, Xevals: list, hp: dict, inner_frac: float, seed: int, device: str = "cpu",
                    return_history: bool = False):
    import torch
    from torch import nn

    torch.manual_seed(seed)
    torch.set_num_threads(1)
    rng = np.random.default_rng(seed)
    tr, va = _inner_split(len(ytr), inner_frac, rng)
    mu_x, sd_x = Xtr[tr].mean(0), Xtr[tr].std(0) + 1e-6          # scaler fitted on proper-training rows only
    mu_y, sd_y = ytr[tr].mean(), ytr[tr].std() + 1e-9

    def prep(X):
        return torch.tensor((X - mu_x) / sd_x, dtype=torch.float32, device=device)

    xt, xv = prep(Xtr[tr]), prep(Xtr[va])
    yt = torch.tensor((ytr[tr] - mu_y) / sd_y, dtype=torch.float32, device=device)
    yv = torch.tensor((ytr[va] - mu_y) / sd_y, dtype=torch.float32, device=device)
    layers, d = [], xt.shape[1]
    for h in hp["hidden"]:
        layers += [nn.Linear(d, h), nn.ReLU(), nn.Dropout(hp["dropout"])]
        d = h
    net = nn.Sequential(*layers, nn.Linear(d, 1)).to(device)
    opt = torch.optim.AdamW(net.parameters(), lr=hp["lr"], weight_decay=hp["weight_decay"])
    lossf = nn.MSELoss()
    best, best_state, bad, hist = float("inf"), None, 0, []
    g = torch.Generator().manual_seed(seed)
    for ep in range(hp["max_epochs"]):
        net.train()
        perm = torch.randperm(len(xt), generator=g)
        tl = 0.0
        for i in range(0, len(xt), hp["batch_size"]):
            b = perm[i:i + hp["batch_size"]]
            opt.zero_grad()
            loss = lossf(net(xt[b]).squeeze(1), yt[b])
            loss.backward()
            opt.step()
            tl += float(loss.detach()) * len(b)
        net.eval()
        with torch.no_grad():
            vl = float(lossf(net(xv).squeeze(1), yv))
        hist.append((ep, tl / len(xt), vl))
        if vl < best - 1e-6:
            best, bad = vl, 0
            best_state = {k: v.clone() for k, v in net.state_dict().items()}
        else:
            bad += 1
            if bad >= hp["patience"]:
                break
    if best_state is not None:
        net.load_state_dict(best_state)
    net.eval()
    with torch.no_grad():
        preds = [net(prep(X)).squeeze(1).cpu().numpy() * sd_y + mu_y for X in Xevals]
    info = {"epochs": len(hist), "best_val": best}
    if return_history:
        info["history"] = hist
    return preds, info
