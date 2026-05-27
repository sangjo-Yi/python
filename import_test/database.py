from models import Product, Order

# 인메모리 DB (실제로는 SQLite/PostgreSQL 등으로 교체)
_products: dict[str, Product] = {
    "apple":  Product(name="apple",  price=1500, stock=10),
    "banana": Product(name="banana", price=800,  stock=5),
    "orange": Product(name="orange", price=2000, stock=3),
}
_orders: dict[str, Order] = {}


def get_product(name: str) -> Product | None:
    return _products.get(name)

def get_all_products() -> list[Product]:
    return list(_products.values())

def save_order(order: Order) -> None:
    _orders[order.order_id] = order

def get_order(order_id: str) -> Order | None:
    return _orders.get(order_id)

def get_all_orders() -> list[Order]:
    return list(_orders.values())