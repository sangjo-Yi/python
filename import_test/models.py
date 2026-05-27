from dataclasses import dataclass, field


@dataclass
class Product:
    name: str
    price: int
    stock: int

    def __str__(self):
        return f"{self.name} (₩{self.price:,}, 재고: {self.stock}개)"


@dataclass
class Order:
    order_id: str
    user_id: int
    product: Product     # Product를 포함 (합성)
    quantity: int

    @property
    def total_price(self) -> int:
        return self.product.price * self.quantity

    def __str__(self):
        return (
            f"[주문 {self.order_id}] "
            f"{self.product.name} × {self.quantity}개 "
            f"= ₩{self.total_price:,}"
        )