
import ast
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"

AMAZON_PATH = DATA_DIR / "amazon.csv"

# Support either filename if it exists
FLIPKART_PATHS = [
    DATA_DIR / "flipkart.csv",
    DATA_DIR / "flipkart_com-ecommerce_sample.csv",
]

FLIPKART_PATH = next(
    (path for path in FLIPKART_PATHS if path.exists()),
    None
)

OUTPUT_PATH = DATA_DIR / "product_catalogue.csv"

if not AMAZON_PATH.exists():
    raise FileNotFoundError(f"Amazon dataset not found: {AMAZON_PATH}")

if FLIPKART_PATH is None:
    raise FileNotFoundError("Flipkart dataset not found.")


# --------------------------------------------------
# 2. COMMON HELPER FUNCTIONS
# --------------------------------------------------

def extract_flipkart_category(value):
    """Extract category levels from Flipkart category data."""

    if pd.isna(value):
        return []

    try:
        parsed = ast.literal_eval(value)

        if not isinstance(parsed, list) or not parsed:
            return []

        return [
            level.strip()
            for level in parsed[0].split(">>")
            if level.strip()
        ]

    except (ValueError, SyntaxError, TypeError, IndexError):
        return []


def extract_amazon_category(value):
    """Extract category levels from Amazon category data."""

    if pd.isna(value):
        return []

    return [
        level.strip()
        for level in str(value).split("|")
        if level.strip()
    ]


def extract_first_image(value):
    """Extract the first image URL from Flipkart image data."""

    if pd.isna(value):
        return None

    try:
        parsed = ast.literal_eval(value)

        if isinstance(parsed, list):
            return parsed[0] if parsed else None

    except (ValueError, SyntaxError, TypeError):
        pass

    return str(value).strip() or None


def category_columns(category_levels):
    """Return standardized category fields."""

    return {
        "category": category_levels[0] if len(category_levels) > 0 else None,
        "subcategory": category_levels[1] if len(category_levels) > 1 else None,
        "product_type": category_levels[-1] if category_levels else None,
        "category_path": " > ".join(category_levels) if category_levels else None,
    }


# --------------------------------------------------
# 3. CLEAN FLIPKART DATASET
# --------------------------------------------------

print("Loading Flipkart dataset...")

df_fk = pd.read_csv(FLIPKART_PATH)

# Convert prices into numeric values
df_fk["retail_price"] = pd.to_numeric(
    df_fk["retail_price"], errors="coerce"
)

df_fk["discounted_price"] = pd.to_numeric(
    df_fk["discounted_price"], errors="coerce"
)

# Calculate discount safely
valid_retail_price = df_fk["retail_price"].where(
    df_fk["retail_price"] > 0
)

df_fk["discount_percentage"] = (
    (valid_retail_price - df_fk["discounted_price"])
    / valid_retail_price
) * 100

# Clean ratings
df_fk["rating"] = pd.to_numeric(
    df_fk["product_rating"].replace(
        "No rating available", pd.NA
    ),
    errors="coerce"
)

# Clean brands
df_fk["brand_original"] = df_fk["brand"]

df_fk["brand_clean"] = (
    df_fk["brand"]
    .astype("string")
    .str.strip()
    .replace("", pd.NA)
)

# Remove obvious colour values mistakenly stored as brands
possible_colors = {
    "black", "white", "red", "pink",
    "blue", "purple", "green", "yellow"
}

df_fk.loc[
    df_fk["brand_clean"].str.lower().isin(possible_colors).fillna(False),
    "brand_clean"
] = pd.NA

# Extract category hierarchy
df_fk["category_levels"] = (
    df_fk["product_category_tree"]
    .apply(extract_flipkart_category)
)

fk_categories = pd.DataFrame(
    df_fk["category_levels"].apply(category_columns).tolist(),
    index=df_fk.index
)

# Extract first image
df_fk["image_url"] = df_fk["image"].apply(extract_first_image)

# Create standardized catalogue
df_flipkart_catalogue = pd.DataFrame({
    "product_id": "FK_" + df_fk["uniq_id"].astype(str),
    "source": "Flipkart",
    "name": df_fk["product_name"].astype("string").str.strip(),
    "category": fk_categories["category"],
    "subcategory": fk_categories["subcategory"],
    "product_type": fk_categories["product_type"],
    "category_path": fk_categories["category_path"],
    "brand": df_fk["brand_clean"],
    "price": df_fk["discounted_price"],
    "original_price": df_fk["retail_price"],
    "discount_percentage": df_fk["discount_percentage"],
    "rating": df_fk["rating"],
    "description": df_fk["description"],
    "image_url": df_fk["image_url"],
    "product_url": df_fk["product_url"]
})

print("Flipkart cleaning completed.")


# --------------------------------------------------
# 4. CLEAN AMAZON DATASET
# --------------------------------------------------

print("Loading Amazon dataset...")

df_amz = pd.read_csv(AMAZON_PATH)

# Clean prices
df_amz["price"] = pd.to_numeric(
    df_amz["discounted_price"]
    .astype("string")
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False),
    errors="coerce"
)

df_amz["original_price"] = pd.to_numeric(
    df_amz["actual_price"]
    .astype("string")
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False),
    errors="coerce"
)

# Clean discount percentage
df_amz["discount_percentage"] = pd.to_numeric(
    df_amz["discount_percentage"]
    .astype("string")
    .str.replace("%", "", regex=False),
    errors="coerce"
)

# Clean ratings
df_amz["rating"] = pd.to_numeric(
    df_amz["rating"], errors="coerce"
)

# Extract category hierarchy
df_amz["category_levels"] = (
    df_amz["category"]
    .apply(extract_amazon_category)
)

amz_categories = pd.DataFrame(
    df_amz["category_levels"].apply(category_columns).tolist(),
    index=df_amz.index
)

# Create standardized catalogue
df_amazon_catalogue = pd.DataFrame({
    "product_id": "AMZ_" + df_amz["product_id"].astype(str),
    "source": "Amazon",
    "name": df_amz["product_name"].astype("string").str.strip(),
    "category": amz_categories["category"],
    "subcategory": amz_categories["subcategory"],
    "product_type": amz_categories["product_type"],
    "category_path": amz_categories["category_path"],
    "brand": pd.NA,
    "price": df_amz["price"],
    "original_price": df_amz["original_price"],
    "discount_percentage": df_amz["discount_percentage"],
    "rating": df_amz["rating"],
    "description": df_amz["about_product"],
    "image_url": df_amz["img_link"],
    "product_url": df_amz["product_link"]
})

print("Amazon cleaning completed.")


# --------------------------------------------------
# 5. COMBINE BOTH DATASETS
# --------------------------------------------------

df_catalogue = pd.concat(
    [df_amazon_catalogue, df_flipkart_catalogue],
    ignore_index=True
)

# Standardize empty text values
text_columns = [
    "name", "category", "subcategory", "product_type",
    "category_path", "brand", "description",
    "image_url", "product_url"
]

for column in text_columns:
    df_catalogue[column] = (
        df_catalogue[column]
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
    )

# Preserve all source records; do not remove products
# simply because their names or prices are similar.

# Save unified catalogue
df_catalogue.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8"
)


# --------------------------------------------------
# 6. FINAL VALIDATION
# --------------------------------------------------

print("\n" + "=" * 50)
print("ORDERPILOT AI - PRODUCT CATALOGUE")
print("=" * 50)

print("Amazon products:", len(df_amazon_catalogue))
print("Flipkart products:", len(df_flipkart_catalogue))
print("Total products:", len(df_catalogue))

print("\nCatalogue shape:", df_catalogue.shape)

print("\nProducts by source:")
print(df_catalogue["source"].value_counts())

print("\nMissing values:")
print(df_catalogue.isna().sum())

print("\nDuplicate product IDs:",
      df_catalogue["product_id"].duplicated().sum())

print("\nSample products:")
print(
    df_catalogue[
        ["product_id", "source", "name", "category", "brand", "price"]
    ].head(10).to_string(index=False)
)

print("\nCatalogue saved successfully:")
print(OUTPUT_PATH)
