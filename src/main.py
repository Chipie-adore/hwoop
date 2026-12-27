from src.Classes import Product, Category


if __name__ == "__main__":
    product1 = Product(
        "Samsung",
        "256GB",
        100000,
        5
    )

    product2 = Product(
        "iPhone",
        "512GB",
        120000,
        3
    )

    category = Category(
        "Смартфоны",
        "Мобильные телефоны"
    )

    category.add_product(product1)
    category.add_product(product2)

    print(category.products)
