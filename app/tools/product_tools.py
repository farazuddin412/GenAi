
import csv
from pathlib import Path
from langchain_core.tools import tool


PRODUCT_FILE = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "product_catalogue.csv"
)


CATEGORY_ALIASES = {
    "laptop": {"laptop", "laptops", "notebook", "notebooks"},
    "mobile": {"mobile", "mobiles", "smartphone", "smartphones"},
    "phone": {"mobile", "mobiles", "smartphone", "smartphones"},
    "tv": {"tv", "television", "televisions", "smart tv", "smart televisions"},
    "headphones": {"headphone", "headphones"},
    "earphones": {"earphone", "earphones"},
}


def get_category_segments(product):
    """
    Extract category labels from structured catalogue fields.
    Descriptions are deliberately excluded to avoid false matches.
    """
    segments = []

    fields = (
        "category",
        "subcategory",
        "product_type",
        "category_path",
    )

    for field in fields:
        value = product.get(field, "") or ""

        # Both datasets may use different category separators.
        value = value.replace(">>", ">").replace("|", ">")

        for segment in value.split(">"):
            segments.append(
                segment.strip().lower()
            )

    return segments


@tool
def search_products(
    category: str,
    max_price: float
) -> list[dict]:
    """
    Search the product catalogue by its actual category
    and maximum price. Prices are in Indian Rupees (INR).
    """

    with open(
        PRODUCT_FILE,
        "r",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        products = list(csv.DictReader(file))

    requested_category = category.strip().lower()

    aliases = CATEGORY_ALIASES.get(
        requested_category,
        {requested_category}
    )

    category_matches = []

    for product in products:
        category_segments = get_category_segments(product)

        if any(segment in aliases for segment in category_segments):
            category_matches.append(product)

    results = []

    for product in category_matches:
        try:
            price = float(product.get("price", 0))
        except (ValueError, TypeError):
            continue

        if price <= max_price:
            results.append({
                "product_id": product.get("product_id"),
                "name": product.get("name"),
                "category": product.get("category"),
                "product_type": product.get("product_type"),
                "brand": product.get("brand"),
                "price": price,
                "original_price": product.get("original_price"),
                "rating": product.get("rating"),
                "source": product.get("source"),
                "product_url": product.get("product_url"),
            })

    return results
