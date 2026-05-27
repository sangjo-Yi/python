from models import Product, Order
from database import get_product, get_all_products, save_order, get_order, get_all_orders
import uuid


def check_stock(product_name: str) -> int:
    """재고 수량 반환"""
    product = get_product(product_name)
    return product.stock if product else 0


def place_order(user_id: int, product_name: str, quantity: int) -> Order | None:
    """주문 처리 — 재고 확인 후 저장"""
    product = get_product(product_name)
    if not product:
        print(f"  ✗ 상품 없음: {product_name}")
        return None
    if product.stock < quantity:
        print(f"  ✗ 재고 부족: {product.stock}개 남음 (요청: {quantity}개)")
        return None

    order = Order(
        order_id=str(uuid.uuid4())[:8],
        user_id=user_id,
        product=product,
        quantity=quantity,
    )
    product.stock -= quantity   # 재고 차감
    save_order(order)           # DB에 저장
    return order


def get_order_summary(order_id: str) -> str:
    """주문 요약 문자열 반환"""
    order = get_order(order_id)
    if not order:
        return f"주문을 찾을 수 없음: {order_id}"
    return str(order)


def list_products() -> list[Product]:
    """전체 상품 목록 반환"""
    return get_all_products()


def list_orders() -> list[Order]:
    """전체 주문 목록 반환"""
    return get_all_orders()