from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum

MAX_ACTIVE_ORDERS = 4


class OrderStatus(Enum):
    CREATED = "створено"
    ASSIGNED = "призначено"
    DELIVERED = "доставлено"


class DeliveryError(Exception):
    """Базова помилка модуля доставки."""


class CourierOverloadedError(DeliveryError):
    """У курʼєра вже 4 активні замовлення."""


class OrderStateError(DeliveryError):
    """Дія неможлива в поточному стані замовлення."""


@dataclass(frozen=True)
class Address:
    city: str
    street: str
    building: str

    def __str__(self) -> str:
        return f"{self.city}, {self.street}, {self.building}"


class Order:
    def __init__(self, order_id: int, address: Address, created_at: datetime) -> None:
        self.order_id = order_id
        self.address = address
        self.created_at = created_at
        self.status = OrderStatus.CREATED
        self.courier: "Courier | None" = None
        self.delivered_at: datetime | None = None

    def mark_delivered(self, at: datetime) -> None:
        """Юз-кейс 3: позначити замовлення доставленим."""
        if self.status is not OrderStatus.ASSIGNED:
            raise OrderStateError(
                f"Замовлення {self.order_id} має статус «{self.status.value}», "
                "доставити можна лише призначене"
            )
        self.status = OrderStatus.DELIVERED
        self.delivered_at = at


@dataclass
class Courier:
    name: str
    orders: list[Order] = field(default_factory=list)

    def active_orders(self) -> list[Order]:
        return [o for o in self.orders if o.status is OrderStatus.ASSIGNED]

    def assign(self, order: Order) -> None:
        """Юз-кейс 2: призначити замовлення курʼєру."""
        if order.status is not OrderStatus.CREATED:
            raise OrderStateError(
                f"Замовлення {order.order_id} уже має статус «{order.status.value}»"
            )
        if len(self.active_orders()) >= MAX_ACTIVE_ORDERS:
            raise CourierOverloadedError(
                f"{self.name}: уже {MAX_ACTIVE_ORDERS} активні замовлення"
            )
        order.status = OrderStatus.ASSIGNED
        order.courier = self
        self.orders.append(order)