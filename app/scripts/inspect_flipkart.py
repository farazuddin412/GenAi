
import pandas as pd
from pathlib import Path

# Locate the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Load Flipkart dataset
FILE_PATH = PROJECT_ROOT / "data" / "flipkart.csv"

df = pd.read_csv(FILE_PATH)

# 1. Dataset dimensions
print("\n--- Dataset Shape ---")
print(df.shape)

# 2. Column names
print("\n--- Column Names ---")
print(df.columns.tolist())

# 3. First five records
print("\n--- First Five Records ---")
print(df.head().to_string())

# 4. Data types
print("\n--- Data Types ---")
print(df.dtypes)

# 5. Missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# 6. Duplicate rows
print("\n--- Duplicate Rows ---")
print(df.duplicated().sum())


# 7. Inspect product ratings
print("\n--- Product Rating Samples ---")
print(df["product_rating"].value_counts().head(15))

print("\n--- Overall Rating Samples ---")
print(df["overall_rating"].value_counts().head(15))

# 8. Inspect product categories
print("\n--- Category Samples ---")
print(df["product_category_tree"].head(10).to_string(index=False))

# 9. Inspect product specifications
print("\n--- Product Specifications Samples ---")
print(df["product_specifications"].dropna().head(5).to_string(index=False))

# 10. Inspect price ranges
print("\n--- Price Statistics ---")
print(df[["retail_price", "discounted_price"]].describe())

# 11. Inspect brand values
print("\n--- Brand Samples ---")
print(df["brand"].value_counts().head(15))


# 12. Detailed rating inspection

print("\n--- Product Rating Data ---")
print("Data type:", df["product_rating"].dtype)
print("Missing values:", df["product_rating"].isnull().sum())
print("Unique values:", df["product_rating"].nunique())
print(df["product_rating"].value_counts().head(15))

print("\n--- Overall Rating Data ---")
print("Data type:", df["overall_rating"].dtype)
print("Missing values:", df["overall_rating"].isnull().sum())
print("Unique values:", df["overall_rating"].nunique())

# Show actual examples
print("\n--- Rating Examples ---")
print(
    df[["product_rating", "overall_rating"]]
    .head(20)
    .to_string(index=False)
)



# 13. Clean product rating
df["product_rating_num"] = pd.to_numeric(
    df["product_rating"].replace(
        "No rating available", pd.NA
    ),
    errors="coerce"
)

# 14. Clean overall rating
df["overall_rating_num"] = pd.to_numeric(
    df["overall_rating"].replace(
        "No rating available", pd.NA
    ),
    errors="coerce"
)

# 15. Inspect cleaned ratings
print("\n--- Cleaned Ratings ---")
print(
    df[
        [
            "product_rating_num",
            "overall_rating_num"
        ]
    ].head(20)
)

print("\n--- Rating Data Types ---")
print(
    df[
        [
            "product_rating_num",
            "overall_rating_num"
        ]
    ].dtypes
)

print("\n--- Missing Rating Counts ---")
print(
    df[
        [
            "product_rating_num",
            "overall_rating_num"
        ]
    ].isnull().sum()
)

# 16. Check whether both rating columns are identical
print("\n--- Rating Column Comparison ---")
print(
    (
        df["product_rating_num"]
        == df["overall_rating_num"]
    ).sum()
)

df["product_rating_num"] == df["overall_rating_num"]


print("\n--- Are Both Rating Columns Identical? ---")

print(
    df["product_rating_num"].equals(
        df["overall_rating_num"]
    )
)



# Inspect brand alongside product name
print("\n--- Brand and Product Name Samples ---")

print(
    df[["brand", "product_name"]]
    .sample(25, random_state=42)
    .to_string(index=False)
)

# Inspect products with missing brands
print("\n--- Products with Missing Brands ---")

print(
    df[df["brand"].isna()][["brand", "product_name"]]
    .head(15)
    .to_string(index=False)
)


print("\n--- Raw Category Representation ---")

print(repr(df["product_category_tree"].iloc[0]))

print("\n--- Raw Brand Representation ---")

print(repr(df["brand"].iloc[0]))