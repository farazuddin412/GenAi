from app.tools.product_tools import search_products

result = search_products.invoke({
    "category": "laptop",
    "max_price": 60000
})

print("Search Results:")
print(result)