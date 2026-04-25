#1
class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

    def borrow(self):
        if not self.available:
            return f"'{self.title}' is already borrowed."
        self.available = False
        return f"You borrowed '{self.title}'."

    def return_book(self):
        if self.available:
            return f"'{self.title}' was not borrowed."
        self.available = True
        return f"You returned '{self.title}'."

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"{self.title} by {self.author} - {status}"

# Example run
library = [
    Book("Pride And Prejudice", "Jane Austen"),
    Book("Hamlet", "William Shakespeare")
]

print(library[0].borrow())
print(library[0].return_book())
for book in library:
    print(book)

#2
class Employee:
    def __init__(self, name, hourly_rate, hours_worked):
        self.name = name
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        if self.hours_worked < 0 or self.hourly_rate < 0:
            return "Invalid input."
        base_hours = min(self.hours_worked, 160)
        overtime_hours = max(self.hours_worked - 160, 0)
        base_salary = base_hours * self.hourly_rate
        overtime_pay = overtime_hours * (1.5 * self.hourly_rate)
        return f"{self.name}: Hours={self.hours_worked}, Salary={base_salary + overtime_pay}"

# Example run
emp1 = Employee("Martin", 200, 170)
emp2 = Employee("Ramports", 150, 160)

print(emp1.calculate_salary())
print(emp2.calculate_salary())

#3
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_product(self, product, quantity):
        if quantity > product.stock:
            return f"Not enough stock for {product.name}."
        product.stock -= quantity
        self.items.append((product, quantity))
        return f"Added {quantity} x {product.name}."

    def remove_product(self, product_name):
        for item in self.items:
            if item[0].name == product_name:
                self.items.remove(item)
                item[0].stock += item[1]
                return f"Removed {item[1]} x {product_name}."
        return f"{product_name} not found in cart."

    def view_cart(self):
        total = sum(p.price * q for p, q in self.items)
        cart_contents = ", ".join([f"{q} x {p.name}" for p, q in self.items])
        return f"Cart: {cart_contents} | Total: ${total}"

# Example run
p1 = Product("Laptop", 1200, 5)
p2 = Product("Phone", 800, 10)

cart = ShoppingCart()
print(cart.add_product(p1, 2))
print(cart.add_product(p2, 1))
print(cart.view_cart())
print(cart.remove_product("Laptop"))
print(cart.view_cart())
