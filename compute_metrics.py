
import pandas as pd
import numpy as np
from scipy.stats import linregress
from pathlib import Path

Path("../data/processed").mkdir(parents=True, exist_ok=True)

df = pd.read_csv("../data/processed/nav_history.csv")
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["amfi_code", "date"])


df["daily_return"] = df.groupby("amfi_code")["nav"].pct_change()

df.to_csv("../data/processed/nav_daily_returns.csv", index=False)

results = []
cagr_results = []
sharpe_results = []
sortino_results = []


risk_free_rate = 0.065
daily_rf = (1 + risk_free_rate) ** (1 / 252) - 1

for code, group in df.groupby("amfi_code"):

    returns = group["daily_return"].dropna()
    nav = group["nav"].dropna()

    if len(returns) < 2:
        continue

    end_nav = nav.iloc[-1]
    start_date = group["date"].iloc[0]
    end_date = group["date"].iloc[-1]
    years = (end_date - start_date).days / 365.25

  
    cagr = (
        ((end_nav / nav.iloc[0]) ** (1 / years) - 1) * 100
        if years > 0 and nav.iloc[0] > 0 else np.nan
    )

    cagr_row = {"amfi_code": code}

    for n in [1, 3, 5]:
        target_date = end_date - pd.DateOffset(years=n)
        past = group[group["date"] <= target_date]

        if len(past) > 0:
            start_nav = past.iloc[-1]["nav"]
            actual_years = (
                end_date - past.iloc[-1]["date"]
            ).days / 365.25

            value = (
                ((end_nav / start_nav) ** (1 / actual_years) - 1) * 100
                if start_nav > 0 and actual_years > 0 else np.nan
            )
        else:
            value = np.nan

        cagr_row[f"CAGR_{n}Y_pct"] = value

    cagr_results.append(cagr_row)

   
    sharpe = (
        (returns.mean() - daily_rf) / returns.std() * np.sqrt(252)
        if returns.std() > 0 else np.nan
    )

    sharpe_results.append({
        "amfi_code": code,
        "Sharpe_Ratio": sharpe
    })

    
    downside = returns[returns < daily_rf]

    downside_std = np.sqrt(
        ((downside - daily_rf) ** 2).mean()
    ) if len(downside) > 0 else np.nan

    sortino = (
        (returns.mean() - daily_rf) / downside_std * np.sqrt(252)
        if pd.notna(downside_std) and downside_std > 0 else np.nan
    )

    sortino_results.append({
        "amfi_code": code,
        "Sortino_Ratio": sortino
    })

   
    drawdown = (nav / nav.cummax()) - 1
    max_drawdown = drawdown.min() * 100

    var = returns.quantile(0.05) * 100
    cvar = returns[returns <= returns.quantile(0.05)].mean() * 100

    results.append({
        "amfi_code": code,
        "CAGR_pct": cagr,
        "Sharpe_Ratio": sharpe,
        "Sortino_Ratio": sortino,
        "Max_Drawdown_pct": max_drawdown,
        "VaR_95_pct": var,
        "CVaR_95_pct": cvar
    })


pd.DataFrame(cagr_results).to_csv(
    "../data/processed/cagr_comparison.csv", index=False
)


sharpe_df = pd.DataFrame(sharpe_results)
sharpe_df = sharpe_df.sort_values("Sharpe_Ratio", ascending=False)
sharpe_df["Rank"] = sharpe_df["Sharpe_Ratio"].rank(
    ascending=False, method="min"
)
sharpe_df.to_csv(
    "../data/processed/sharpe_ranking.csv", index=False
)


pd.DataFrame(sortino_results).to_csv(
    "../data/processed/sortino_ranking.csv", index=False
)


metrics = pd.DataFrame(results)


benchmark_code = 125497

benchmark = df[df["amfi_code"] == benchmark_code][
    ["date", "daily_return"]
].rename(columns={"daily_return": "benchmark_return"})

alpha_beta = []

for code, group in df.groupby("amfi_code"):

    merged = pd.merge(
        group[["date", "daily_return"]],
        benchmark,
        on="date"
    ).dropna()

    if len(merged) > 1 and merged["benchmark_return"].std() > 0:
        beta, intercept, _, _, _ = linregress(
            merged["benchmark_return"],
            merged["daily_return"]
        )

        alpha_beta.append({
            "amfi_code": code,
            "Alpha_Annual_pct": intercept * 252 * 100,
            "Beta": beta
        })

metrics = metrics.merge(
    pd.DataFrame(alpha_beta),
    on="amfi_code",
    how="left"
)

metrics.to_csv(
    "../data/processed/compute_metrics.csv",
    index=False
)

