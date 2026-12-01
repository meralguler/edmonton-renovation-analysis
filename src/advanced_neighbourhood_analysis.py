import pandas as pd

import matplotlib.pyplot as plt

df = pd.read_csv(
    "data/raw/General_Building_Permits_20261121.csv",
    low_memory=False
)

home = df[df["JOB_CATEGORY"] == "Home Improvement"]

renovations = home[
    home["JOB_DESCRIPTION"].str.contains(
        "renovat|alterat|remodel",
        case=False,
        na=False
    )
]

recent = renovations[renovations["YEAR"].between(2023, 2025)]

top10_names = recent["NEIGHBOURHOOD"].value_counts().head(10).index

top10 = recent[
    recent["NEIGHBOURHOOD"].isin(top10_names)
]

yearly = top10.groupby(
    ["NEIGHBOURHOOD", "YEAR"]
).size().unstack(fill_value=0)

yearly = yearly.reindex(top10_names)

print("\nTop 10 Neighbourhoods: Yearly Permit Counts")
print(yearly.to_string())

percentage_change = yearly.pct_change(axis=1) * 100

print("\nYear-over-Year Percentage Change (%):")
print(percentage_change.round(1).to_string())

average_change = (
    percentage_change[[2024, 2025]]
    .abs()
    .mean(axis=1)
    .sort_values()
)

print("\nAverage Absolute Yearly Change (%):")
print(average_change.round(1).to_string())

plot_data = average_change.sort_values(ascending=False)

plt.figure(figsize=(12, 7))

plt.barh(plot_data.index, plot_data.values)

plt.title("Average Absolute Yearly Permit Change (2023-2025)")
plt.xlabel("Average Absolute Percentage Change (%)")
plt.ylabel("Neighbourhood")

plt.tight_layout()

plt.savefig(
    "figures/neighbourhood_volatility.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()