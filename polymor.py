import math
# ===== Q9: Polymorphism - Shape Area Overriding =====
class Shape:
    def area(self):
        return 0

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):  
        return math.pi * self.r * self.r

class Rectangle(Shape):
    def __init__(self, l, b):
        self.l = l
        self.b = b
    def area(self):  
        return self.l * self.b

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self): 
        return self.side * self.side

# ===== Q10: Polymorphism - Payment Method =====
class Payment:
    def pay(self, amount):
        print(f"Paid {amount} using generic payment")

class CreditCard(Payment):
    def pay(self, amount):  
        print(f"Q10: Paid {amount} using Credit Card")

class UPI(Payment):
    def pay(self, amount):  
        print(f"Q10: Paid {amount} using UPI")

class NetBanking(Payment):
    def pay(self, amount):  
        print(f"Q10: Paid {amount} using Net Banking")

# ===== Q11: Polymorphism - Employee Salary Calculation =====
class Employee:
    def calculate_salary(self):
        return 0

class FullTimeEmployee(Employee):
    def __init__(self, basic, bonus):
        self.basic = basic
        self.bonus = bonus
    def calculate_salary(self):  
        return self.basic + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, hours, rate):
        self.hours = hours
        self.rate = rate
    def calculate_salary(self):  
        return self.hours * self.rate

class ContractEmployee(Employee):
    def __init__(self, fixed_amount):
        self.fixed_amount = fixed_amount
    def calculate_salary(self): 
        return self.fixed_amount

# ===== Q12: Method Overloading using default arguments =====
class Calculator:
    def add(self, a, b, c=0):  
        result = a + b + c
        if c == 0:
            print(f"Q12: Sum of 2 numbers {a} + {b} = {result}")
        else:
            print(f"Q12: Sum of 3 numbers {a} + {b} + {c} = {result}")
