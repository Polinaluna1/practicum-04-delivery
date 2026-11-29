from datetime import datetime

import pytest

from delivery.models import (Address, Courier, CourierOverloadedError, Order,
                             OrderStateError, OrderStatus)

NOW = datetime(2026, 12, 7, 10, 0)
ADDR = Address("Чернігів", "вул. Шевченка", "1")


def make_order(n=1):
    return Order(n, ADDR, NOW)


def test_create_order_has_created_status():
    order = make_order()
    assert order.status is OrderStatus.CREATED
    assert order.courier is None


def test_assign_order_to_courier():
    courier, order = Courier("Бондар П."), make_order()
    courier.assign(order)
    assert order.status is OrderStatus.ASSIGNED
    assert order.courier is courier


def test_mark_delivered():
    courier, order = Courier("Бондар П."), make_order()
    courier.assign(order)
    order.mark_delivered(datetime(2026, 12, 7, 11, 0))
    assert order.status is OrderStatus.DELIVERED
    assert order.delivered_at == datetime(2026, 12, 7, 11, 0)


def test_fifth_order_is_rejected():
    courier = Courier("Бондар П.")
    for i in range(1, 5):
        courier.assign(make_order(i))
    with pytest.raises(CourierOverloadedError):
        courier.assign(make_order(5))


def test_exactly_four_orders_is_allowed():
    courier = Courier("Бондар П.")
    for i in range(1, 5):
        courier.assign(make_order(i))
    assert len(courier.active_orders()) == 4


def test_delivered_order_frees_slot():
    courier = Courier("Бондар П.")
    orders = [make_order(i) for i in range(1, 5)]
    for o in orders:
        courier.assign(o)
    orders[0].mark_delivered(NOW)
    courier.assign(make_order(5))
    assert len(courier.active_orders()) == 4


def test_deliver_unassigned_order_rejected():
    with pytest.raises(OrderStateError):
        make_order().mark_delivered(NOW)


def test_assign_twice_rejected():
    courier, order = Courier("Бондар П."), make_order()
    courier.assign(order)
    with pytest.raises(OrderStateError):
        courier.assign(order)