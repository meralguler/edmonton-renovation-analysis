import pandas as pd

df = pd.read_csv(
    "data/raw/General_Building_Permits_20261121.csv",
    low_memory=False
)

print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))

print("\nMissing Values:")
print(df.isna().sum().sort_values(ascending=False).head(10))

important_columns = [
    "JOB_CATEGORY",
    "JOB_DESCRIPTION",
    "NEIGHBOURHOOD",
    "YEAR"
]

print("\nMissing Values in Important Columns:")

print(df[important_columns].isna().sum())

print("\nExact Duplicate Rows:")
print(df.duplicated().sum())

print("\nData Types of Important Columns:")
print(df[important_columns].dtypes)

home = df[df["JOB_CATEGORY"] == "Home Improvement"]

renovations = home[
    home["JOB_DESCRIPTION"].str.contains(
        "renovat|alterat|remodel",
        case=False,
        na=False
    )
]

print("\nRenovation-Related Records:", len(renovations))

print("\nMissing Values in Renovation Records:")
print(renovations[important_columns].isna().sum())

recent = renovations[
    renovations["YEAR"].between(2023, 2025)
]

print("\nRecords from 2023 to 2025:")
print(len(recent))

print("\nMissing Neighbourhoods (2023-2025):")
print(recent["NEIGHBOURHOOD"].isna().sum())

print("\nRecords by Year:")
print(recent.groupby("YEAR").size())