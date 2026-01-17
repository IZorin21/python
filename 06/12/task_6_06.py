class CoffeeOrder:
    
    BASE_PRICES = {
        "Espresso": 3.00,
        "Cappuccino": 4.50,
        "Latte": 4.75
    }

    SIZE_EXTRA = {
        "S": 0.0,
        "M": 0.50,
        "L": 1.00 
    }

    def __init__(self, customer_name, coffee_type, size):
        self.customer_name = customer_name
        self.coffee_type = coffee_type
        self.size = size

    def calculate_price(self):
        base_price = CoffeeOrder.BASE_PRICES.get(self.coffee_type, 0)
        extra = CoffeeOrder.SIZE_EXTRA.get(self.size, 0)
        return base_price + extra
    
    def display_order(self):
        price = self.calculate_price()
        print(f"Замовлення для {self.customer_name}: {self.size} {self.coffee_type} - {price:.2f} грн.")


class CoffeeShop:

    def __init__(self, name):
        self.name = name
        self.orders = []

    def take_order(self, order):
        if isinstance(order, CoffeeOrder):
            self.orders.append(order)
        else:
            print("Можна додавати тільки об'єкти CoffeeOrder")

    def list_orders(self):
        print(f"Список замовлень у кав'ярні '{self.name}':")
        for order in self.orders:
            order.display_order()

    def total_revenue(self):
        total = sum(order.calculate_price() for order in self.orders)
        print(f"Загальний дохід: {total:.2f} грн.")


