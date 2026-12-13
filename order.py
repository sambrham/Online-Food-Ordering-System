
class Order:
    order_count = 1000

    def __init__(self, customer_name, items, total):
        Order.order_count += 1

        self.order_id = Order.order_count
        self.customer_name = customer_name
        self.items = list(items)
        self.total = total
        self.status = "Confirmed"

    def display_order(self):
        print("\n========== ORDER DETAILS ==========")
        print("Order ID:", self.order_id)
        print("Customer:", self.customer_name)

        for item in self.items:
            print(item.name, "- Rs.", item.price)

        print("Total Amount: Rs.", self.total)
        print("Order Status:", self.status)
