
import threading

# Create Order class
class Order:
    def __init__(self, oid, product, quantity, stock):
        self.oid = oid
        self.product = product
        self.quantity = quantity
        self.stock = stock

    # Place order
    def place_order(self):
        print("\nOrder Processing")
        print("Order ID:", self.oid)
        print("Product Name:", self.product)
        print("Quantity:", self.quantity)

    # Update stock
    def update_stock(self):
        self.stock = self.stock - self.quantity
        print("\nStock Updated Successfully")

    # Display order
    def display_order(self):
        print("\n----- Order Details -----")
        print("Order ID:", self.oid)
        print("Product:", self.product)
        print("Quantity:", self.quantity)
        print("Available Stock:", self.stock)


try:
    # Accept details
    oid = input("Enter Order ID: ")

    if not oid.isdigit():
        raise ValueError("Invalid Order ID")

    product = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    if quantity > stock:
        raise ValueError("Ordered quantity is greater than available stock")

    # Create object
    o = Order(oid, product, quantity, stock)

    # Create two threads
    t1 = threading.Thread(target=o.place_order)
    t2 = threading.Thread(target=o.update_stock)

    # Start threads
    t1.start()
    t1.join()

    t2.start()
    t2.join()

    # Display updated stock
    o.display_order()

except ValueError as e:
    print("Error:", e)
