
import json
from pathlib import Path
from langchain_core.tools import tool


PRODUCT_FILE = (
    Path(__file__).resolve().parents[2]
    / "data"
    / "orders.json"
)

@tool
def search_orders(
    order_id: str,
) -> list[dict]:
    """
    Search the order catalog for order
    belonging to a order id.
    """
    with open(PRODUCT_FILE, "r", encoding="utf-8") as file:
        products = json.load(file)

    results = [
        product
        for product in products
        if product["category"].lower() == category.lower()
        and product["price"] <= max_price
    ]

    return results
