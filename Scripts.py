import pandas as pd

# Load cleaned inventory data
file_path = "../data/Inventory Cleaned Data.xlsx"

df = pd.read_excel(file_path)

# Basic info
print("Dataset Shape:", df.shape)
print(df.head())

# Example: Total Physical Value by Subject Group
summary = df.groupby("Subject group")["Physical value"].sum()

# Save summary
summary.to_excel("../data/summary_physical_value.xlsx")

print("Summary file created successfully.")
