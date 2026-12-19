from src.Classes import Product, Category


def test_product_init():
    product1 = Product(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5)
    product2 = Product(
        "Iphone 15",

        "512GB, Gray space",
        210000.0,
        8)
    product3 = Product(
        "Xiaomi Redmi Note 11",
        "1024GB, Синий",
        31000.0,
        14)

    assert product1.name == "Samsung Galaxy S23 Ultra"
    assert product1.description == "256GB, Серый цвет, 200MP камера"
    assert product1.price == 180000.0
    assert product1.quantity == 5

    assert product2.name == "Iphone 15"
    assert product2.description == "512GB, Gray space"
    assert product2.price == 210000.0
    assert product2.quantity == 8

    assert product3.name == "Xiaomi Redmi Note 11"
    assert product3.description == "1024GB, Синий"
    assert product3.price == 31000.0
    assert product3.quantity == 14


def test_category_init():
    product1 = Product(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5)
    product2 = Product(
        "Iphone 15",
        "512GB, Gray space",
        210000.0,
        8)
    product3 = Product(
        "Xiaomi Redmi Note 11",
        "1024GB, Синий",
        31000.0,
        14)

    category1 = Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации,"
        " но и получения дополнительных функций для удобства жизни",
        [product1, product2, product3])
    assert category1.name == "Смартфоны"
    assert category1.description == ("Смартфоны, как средство "
                                     "не только коммуникации, "
                                     "но и получения дополнительных "
                                     "функций для удобства жизни")
    assert category1.products == [product1, product2, product3]


def test_products_count():
    Category.product_count = 0

    product1 = Product(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5)
    product2 = Product(
        "Iphone 15",
        "512GB, Gray space",
        210000.0,
        8)
    product3 = Product(
        "Xiaomi Redmi Note 11",
        "1024GB, Синий",
        31000.0,
        14)
    product4 = Product(
        "55\" QLED 4K",
        "Фоновая подсветка",
        123000.0,
        7)

    Category(
        "Телевизоры",
        "Современный телевизор, который позволяет "
        "наслаждаться просмотром, "
        "станет вашим другом и помощником",
        [product4])
    Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, "
        "но и получения дополнительных функций для удобства жизни",
        [product1, product2, product3])

    assert Category.product_count == 4


def test_category_count():
    Category.category_count = 0

    product1 = Product(
        "Samsung Galaxy S23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000.0,
        5)
    product2 = Product(
        "Iphone 15",
        "512GB, Gray space",
        210000.0,
        8)
    product3 = Product(
        "Xiaomi Redmi Note 11",
        "1024GB, Синий",
        31000.0,
        14)
    product4 = Product(
        "55\" QLED 4K",
        "Фоновая подсветка",
        123000.0,
        7)

    Category(
        "Телевизоры",
        "Современный телевизор, который позволяет "
        "наслаждаться просмотром, станет вашим другом и помощником",
        [product4])
    Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, "
        "но и получения дополнительных функций для удобства жизни",
        [product1, product2, product3])

    assert Category.category_count == 2
