from datetime import datetime

from delivery.models import Address, Courier, DeliveryError, Order


def main() -> None:
    now = datetime(2026, 12, 7, 10, 0)
    courier = Courier("Бондар П.")

    print("Юз-кейс 1: створити замовлення")
    orders = []
    for i in range(1, 6):
        order = Order(i, Address("Чернігів", "вул. Шевченка", str(i)), now)
        orders.append(order)
        print(f"  Замовлення №{order.order_id}: {order.address}, {order.status.value}")

    print("\nЮз-кейс 2: призначити замовлення курʼєру")
    for order in orders[:4]:
        courier.assign(order)
        print(f"  №{order.order_id} -> {courier.name} ({order.status.value})")

    print("\nПорушення правила: п'яте одночасне замовлення")
    try:
        courier.assign(orders[4])
    except DeliveryError as e:
        print(f"  Відмова ({type(e).__name__}): {e}")

    print("\nЮз-кейс 3: позначити замовлення доставленим")
    orders[0].mark_delivered(datetime(2026, 12, 7, 11, 30))
    print(f"  №{orders[0].order_id}: {orders[0].status.value} о {orders[0].delivered_at:%H:%M}")
    print(f"  Активних у курʼєра: {len(courier.active_orders())}")


if __name__ == "__main__":
    main()