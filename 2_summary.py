# Load the third-class passenger data.
import pandas as pd

third_class = pd.read_csv("third_class.csv")

# Calculate the mean survival value for each sex.
survival = third_class.groupby("Sex").agg({"Survived": "mean"})

# Save the summary data.
survival.to_csv("survival.csv")
