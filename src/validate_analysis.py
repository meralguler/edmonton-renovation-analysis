import pandas as pd

df = pd.read_csv(
    "data/raw/General_Building_Permits_20261121.csv",
    low_memory=False
)

def validate_data(data):
    assert len(data) > 0
    assert "YEAR" in data.columns
    assert "NEIGHBOURHOOD" in data.columns

    assert data["YEAR"].notna().all(), "YEAR contains missing values"

    print("Missing neighbourhood values:", data["NEIGHBOURHOOD"].isna().sum())
    print("Missing job descriptions:", data["JOB_DESCRIPTION"].isna().sum())

    print("Data validation passed!")
    print("Total records:", len(data))
    missing_neighbourhood_pct = data["NEIGHBOURHOOD"].isna().mean() * 100
    missing_description_pct = data["JOB_DESCRIPTION"].isna().mean() * 100

    print(f"Missing neighbourhood rate: {missing_neighbourhood_pct:.3f}%")
    print(f"Missing job description rate: {missing_description_pct:.3f}%")


validate_data(df)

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

print("\nRECENT DATA VALIDATION")
print("Selected records:", len(recent))
print("Missing neighbourhood:", recent["NEIGHBOURHOOD"].isna().sum())
print("Missing year:", recent["YEAR"].isna().sum())

assert len(recent) > 0, "No matching records found"
assert recent["NEIGHBOURHOOD"].notna().all(), "Missing neighbourhood values"

print("Recent data validation passed!")