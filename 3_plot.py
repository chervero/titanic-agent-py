# Load the survival summary data.
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

survival = pd.read_csv("survival.csv")

# Create a figure with a publication-sized layout.
fig, ax = plt.subplots(figsize=(6, 4))

# Draw one differently colored bar for each sex category.
sns.barplot(
    data=survival,
    x="Sex",
    y="Survived",
    hue="Sex",
    palette={"female": "#4C78A8", "male": "#F58518"},
    legend=False,
    ax=ax,
)

# Add descriptive axis labels and a plot title.
ax.set_xlabel("Sex")
ax.set_ylabel("Mean survival (proportion)")
ax.set_title("Mean Survival by Sex Among Third-Class Passengers")

# Save a high-resolution image suitable for publication.
fig.savefig("survival.png", dpi=300, bbox_inches="tight")
