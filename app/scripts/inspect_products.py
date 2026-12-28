
import pandas as pd

# Load the Amazon product dataset
df = pd.read_csv("data/amazon.csv")

# 1. Display the number of rows and columns
print("\n--- Dataset Shape ---")
print(df.shape)

# 2. Display all column names
print("\n--- Column Names ---")
print(df.columns.tolist())

# 3. Display the first five records
print("\n--- First Five Records ---")
print(df.head())

# 4. Display column data types
print("\n--- Data Types ---")
print(df.dtypes)

# 5. Count missing values in each column
print("\n--- Missing Values ---")
print(df.isnull().sum())

# 6. Count duplicate rows
print("\n--- Duplicate Rows ---")
print(df.duplicated().sum())



# 7. Inspect values before data cleaning
print("\n--- Price Samples ---")
print(df[["discounted_price", "actual_price"]].head(10))

print("\n--- Discount Percentage Samples ---")
print(df["discount_percentage"].head(10))

print("\n--- Rating Samples ---")
print(df[["rating", "rating_count"]].head(10))

print("\n--- Product Categories ---")
print(df["category"].value_counts().head(15))




# 8. Clean discounted price
df["discounted_price_num"] = pd.to_numeric(
    df["discounted_price"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False),
    errors="coerce"
)

# 9. Clean actual price
df["actual_price_num"] = pd.to_numeric(
    df["actual_price"]
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False),
    errors="coerce"
)

# 10. Clean discount percentage
df["discount_percentage_num"] = pd.to_numeric(
    df["discount_percentage"]
    .str.replace("%", "", regex=False),
    errors="coerce"
)

# 11. Convert rating into a numeric value
df["rating_num"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)

# 12. Clean rating count
df["rating_count_num"] = pd.to_numeric(
    df["rating_count"]
    .str.replace(",", "", regex=False),
    errors="coerce"
)

# Display cleaned values
print("\n--- Cleaned Numeric Columns ---")
print(
    df[
        [
            "discounted_price_num",
            "actual_price_num",
            "discount_percentage_num",
            "rating_num",
            "rating_count_num"
        ]
    ].head(10)
)

# Verify data types
print("\n--- Cleaned Data Types ---")
print(
    df[
        [
            "discounted_price_num",
            "actual_price_num",
            "discount_percentage_num",
            "rating_num",
            "rating_count_num"
        ]
    ].dtypes
)


# Extract the final category from the hierarchy
df["category_leaf"] = (
    df["category"]
    .str.split("|", regex=False)
    .str[-1]
    .str.strip()
)


print("\n--- Extracted Categories ---")
print(df["category_leaf"].head(10))

print("\n--- Extracted Category Counts ---")
print(df["category_leaf"].value_counts().head(20))

print("\n--- Amazon Product Name Samples ---")
print(df["product_name"].head(20).to_string(index=False))

print("\n--- Amazon Product Description Samples ---")
print(df["about_product"].head(10).to_string(index=False))


