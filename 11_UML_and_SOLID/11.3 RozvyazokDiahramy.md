
# Задача 11.3 — Діаграма послідовності

```mermaid
sequenceDiagram
    actor User
    participant Service as OrderService
    participant Repository
    participant Gateway as PaymentGateway
    participant Notifier

    User->>Service: place(order)
    Service->>Repository: save(order)
    Repository-->>Service: saved
    Service->>Gateway: charge(amount)

    alt Оплата успішна
        Gateway-->>Service: success
        Service->>Notifier: send(order)
        Notifier-->>Service: sent
        Service-->>User: Замовлення оформлено
    else Оплата відхилена
        Gateway-->>Service: failure
        Service->>Repository: cancel(order)
        Repository-->>Service: cancelled
        Service-->>User: Помилка оплати
    end
```

