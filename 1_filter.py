# Load the Titanic data.
import pandas as pd

titanic = pd.read_csv("titanic.csv")

# Keep only passengers in third class.
third_class = titanic[titanic["Pclass"] == 3]

# Save the filtered data without adding an extra index column.
third_class.to_csv("third_class.csv", index=False)
