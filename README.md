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
        +address: Address
        +created_at: datetime
        +delivered_at: datetime
        +status: OrderStatus
        +courier: Courier
        +Order(order_id, address, created_at)
        +mark_delivered(at) None
    }
    class Courier {
        +name: str
        +orders: list~Order~
        +assign(order) None
        +active_orders() list~Order~
    }
    Courier "0..1" o-- "*" Order : orders
    Order "*" --> "1" Address
    Order "*" --> "1" OrderStatus
    Courier ..> OrderStatus : використовує
    note for Courier "Правило: не більше 4 активних (ASSIGNED) замовлень"
```

Агрегація `Courier o-- Order`: курʼєр зберігає свої замовлення; одночасно активних (призначених) не більше 4.
Винятки `CourierOverloadedError` і `OrderStateError` наслідують `DeliveryError`; класи залежать від них (залежність).

## Запуск
```
python main.py
pip install -r requirements.txt
python -m pytest
```
Класи нічого не друкують і не читають вводу; час передається параметрами.

## Автори
Polina Prokopenko (діаграма, код, тести), Kateryna Cherevatenko (рев'юер)