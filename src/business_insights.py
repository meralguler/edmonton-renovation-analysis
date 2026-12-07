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

def count_records_by_year(data, year):
    selected = data[data["YEAR"] == year]
    return len(selected)


print("\nYEARLY RECORD SUMMARY")

print("2023:", count_records_by_year(renovations, 2023))
print("2024:", count_records_by_year(renovations, 2024))
print("2025:", count_records_by_year(renovations, 2025))

def calculate_yoy_change(previous, current):
    if previous == 0:
        return None

    change = ((current - previous) / previous) * 100
    return change


count_2023 = count_records_by_year(renovations, 2023)
count_2024 = count_records_by_year(renovations, 2024)
count_2025 = count_records_by_year(renovations, 2025)

growth_2024 = calculate_yoy_change(count_2023, count_2024)
growth_2025 = calculate_yoy_change(count_2024, count_2025)

print("\nYEAR-OVER-YEAR ANALYSIS")
print(f"2024 vs 2023: {growth_2024:.1f}%")
print(f"2025 vs 2024: {growth_2025:.1f}%")

assert calculate_yoy_change(100, 110) == 10.0
assert calculate_yoy_change(100, 90) == -10.0
assert calculate_yoy_change(0, 110) is None

print("\nAll YoY tests passed!")