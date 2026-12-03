import pandas as pd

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

recent = renovations[
    renovations["YEAR"].between(2023, 2025)
]

neighbourhood_counts = recent["NEIGHBOURHOOD"].value_counts()

top_neighbourhood = neighbourhood_counts.idxmax()
top_count = neighbourhood_counts.max()

print("\nBUSINESS INSIGHTS REPORT")
print("------------------------")

print("Highest Permit Activity:", top_neighbourhood)
print("Number of Permit Records:", top_count)

top10_names = neighbourhood_counts.head(10).index

top10 = recent[
    recent["NEIGHBOURHOOD"].isin(top10_names)
]

yearly = top10.groupby(
    ["NEIGHBOURHOOD", "YEAR"]
).size().unstack(fill_value=0)

yearly = yearly.reindex(top10_names)

percentage_change = yearly.pct_change(axis=1) * 100

average_change = (
    percentage_change[[2024, 2025]]
    .abs()
    .mean(axis=1)
)

def find_variation_extremes(changes):
    lowest = changes.idxmin()
    highest = changes.idxmax()
    return lowest, highest

lowest_variation, highest_variation = find_variation_extremes(average_change)

print("\nLowest Annual Variation:", lowest_variation)
print("Highest Annual Variation:", highest_variation)

print(f"Lowest Average Absolute Change: {average_change.loc[lowest_variation]:.1f}%")
print(f"Highest Average Absolute Change: {average_change.loc[highest_variation]:.1f}%")