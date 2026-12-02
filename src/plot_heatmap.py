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

recent = renovations[
    renovations["YEAR"].between(2023, 2025)
]

top10_names = recent["NEIGHBOURHOOD"].value_counts().head(10).index

top10 = recent[
    recent["NEIGHBOURHOOD"].isin(top10_names)
]

yearly = top10.groupby(
    ["NEIGHBOURHOOD", "YEAR"]
).size().unstack(fill_value=0)

yearly = yearly.reindex(top10_names)

print("\nHeatmap Data:")
print(yearly.to_string())

plt.figure(figsize=(12, 7))

plt.imshow(yearly.values, cmap="YlGnBu", aspect="auto")

plt.colorbar(label="Number of Permit Records")

plt.xticks(
    range(len(yearly.columns)),
    yearly.columns
)

plt.yticks(
    range(len(yearly.index)),
    yearly.index
)

plt.title("Edmonton Renovation-Related Permits (2023-2025)")
plt.xlabel("Year")
plt.ylabel("Neighbourhood")

for i in range(len(yearly.index)):
    for j in range(len(yearly.columns)):
        plt.text(
            j, i,
            yearly.iloc[i, j],
            ha="center",
            va="center",
                color="white" if yearly.iloc[i, j] >= 110 else "black"
        )

plt.tight_layout()

plt.savefig(
    "figures/neighbourhood_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()