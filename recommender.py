
import pandas as pd

df = pd.read_csv("../data/processed/scheme_performance.csv")

print("Fund Recommendation System")
risk = input("Enter risk appetite (Low / Moderate / High): ").strip().title()

if risk == "Low":
    funds = df[df["beta"] < 0.8]
elif risk == "Moderate":
    funds = df[(df["beta"] >= 0.8) & (df["beta"] <= 1.2)]
elif risk == "High":
    funds = df[df["beta"] > 1.2]
else:
    print("Invalid risk appetite")
    exit()

top3 = funds.sort_values(
    "sharpe_ratio", ascending=False
).head(3)

print("\nTop 3 Recommended Funds:")
print(top3[["scheme_name", "beta", "sharpe_ratio"]].to_string(index=False))
