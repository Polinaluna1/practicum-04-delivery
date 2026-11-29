# Доставка ліків курʼєром (Практикум 04, варіант 13)

Модуль: замовлення, курʼєр, адреса.
**Правило:** у курʼєра не більше 4 активних (призначених, ще не доставлених) замовлень одночасно.

## Юз-кейси
1. Створити замовлення: `Order(order_id, address, created_at)`
2. Призначити замовлення курʼєру: `Courier.assign(order)`
3. Позначити замовлення доставленим: `Order.mark_delivered(at)`

## Діаграма класів

```mermaid
classDiagram
    class OrderStatus {
        <<enumeration>>
        CREATED
        ASSIGNED
        DELIVERED
    }
    class Address {
        +city: str
        +street: str
        +building: str
    }
    class Order {
        +order_id: int
        +created_at: datetime
        +delivered_at: datetime
        +status: OrderStatus
        +mark_delivered(at) None
    }
    class Courier {
        +name: str
        +assign(order) None
        +active_orders() list~Order~
    }
    Courier "1" o-- "0..4" Order : активні
    Order "*" --> "1" Address
    Order "*" --> "1" OrderStatus
```

Агрегація `Courier o-- Order`: курʼєр має не більше 4 активних замовлень.
Винятки `CourierOverloadedError` і `OrderStateError` наслідують `DeliveryError`; класи залежать від них (залежність).

## Запуск
```
python main.py
pip install -r requirements.txt
python -m pytest
```
Класи нічого не друкують і не читають вводу; час передається параметрами.

## Автори
Пара: Polina Prokopenko, Kateryna Cherevatenko