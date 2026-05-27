from services import (
    place_order,
    check_stock,
    get_order_summary,
    list_products,
    list_orders,
)


def main():
    # ── 1. 전체 상품 목록 출력 ──────────────────────
    print("=== 쇼핑몰 시작 ===\n")
    print("[상품 목록]")
    for p in list_products():
        print(f"  {p}")

    # ── 2. 재고 확인 ────────────────────────────────
    print("\n[재고 확인]")
    for name in ["apple", "banana", "durian"]:
        print(f"  {name}: {check_stock(name)}개")

    # ── 3. 주문 실행 ────────────────────────────────
    print("\n[주문 처리]")
    cases = [
        (1, "apple",  3),   # 정상 주문
        (2, "banana", 10),  # 재고 초과
        (3, "orange", 2),   # 정상 주문
        (4, "durian", 1),   # 없는 상품
    ]
    orders = []
    for user_id, product, qty in cases:
        print(f"  user{user_id} → {product} {qty}개 주문 시도")
        order = place_order(user_id, product, qty)
        if order:
            print(f"  ✓ {get_order_summary(order.order_id)}")
            orders.append(order)

    # ── 4. 주문 내역 출력 ───────────────────────────
    print("\n[전체 주문 내역]")
    for order in list_orders():
        print(f"  {order}")


if __name__ == "__main__":
    main()