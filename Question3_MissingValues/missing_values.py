
import pandas as pd

n = int(input())

categories = []
values = []

for i in range(n):
    category, value = input().split()

    categories.append(category)

    if value == "NA":
        values.append(float("nan"))
    else:
        values.append(float(value))


df = pd.DataFrame({
    "category": categories,
    "value": values
})

missing_count = df["value"].isna().sum()


category_means = df.groupby("category")["value"].transform("mean")


df["value"] = df["value"].fillna(category_means)

# Display missing values filled
print("Missing Values Filled:", missing_count)


averages = df.groupby("category")["value"].mean().sort_index()

print("Category Averages:")

for category, average in averages.items():
    print(f"{category}: {average:.2f}")


df.to_csv("cleaned_data.csv", index=False)
