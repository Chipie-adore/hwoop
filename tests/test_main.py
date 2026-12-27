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
    assert category1.products == (
        "Samsung Galaxy S23 Ultra, 180000.0 руб. Остаток: 5 шт.\n"
        "Iphone 15, 210000.0 руб. Остаток: 8 шт.\n"
        "Xiaomi Redmi Note 11, 31000.0 руб. Остаток: 14 шт.\n"
    )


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


def test_product_price_getter():
    product = Product("Samsung", "256GB", 100000, 5)

    assert product.price == 100000


def test_product_price_setter():
    product = Product("Samsung", "256GB", 100000, 5)

    product.price = 90000

    assert product.price == 90000


def test_product_price_setter_invalid(capsys):
    product = Product("Samsung", "256GB", 100000, 5)

    product.price = 0

    assert product.price == 100000
    assert (
        capsys.readouterr().out.strip()
        == "Цена не должна быть нулевая или отрицательная"
    )


def test_new_product():
    product_data = {
        "name": "Samsung",
        "description": "256GB",
        "price": 100000,
        "quantity": 5
    }

    product = Product.new_product(product_data)

    assert isinstance(product, Product)
    assert product.name == "Samsung"
    assert product.description == "256GB"
    assert product.price == 100000
    assert product.quantity == 5


def test_add_product():
    Category.product_count = 0

    category = Category("Смартфоны", "Описание")

    product = Product("Samsung", "256GB", 100000, 5)

    result = category.add_product(product)

    assert result is None
    assert Category.product_count == 1
    assert "Samsung" in category.products


def test_products_getter():
    category = Category("Смартфоны", "Описание")

    product1 = Product("Samsung", "256GB", 100000, 5)
    product2 = Product("iPhone", "512GB", 120000, 3)

    category.add_product(product1)
    category.add_product(product2)

    expected = (
        "Samsung, 100000 руб. Остаток: 5 шт.\n"
        "iPhone, 120000 руб. Остаток: 3 шт.\n"
    )

    assert category.products == expected

def test_product_str():
    product = Product("Samsung", "256GB", 100000, 5)

    assert str(product) == (
        "Samsung, 100000 руб. Остаток: 5 шт."
    )


def test_category_str():
    product1 = Product("Samsung", "256GB", 100000, 5)
    product2 = Product("iPhone", "512GB", 120000, 3)

    category = Category("Смартфоны", "Описание", [product1, product2])

    assert str(category) == (
        "Смартфоны, количество продуктов: 8 шт."
    )


def test_product_add():
    product1 = Product("Samsung", "256GB", 100000, 5)
    product2 = Product("iPhone", "512GB", 120000, 3)

    assert product1 + product2 == 860000
