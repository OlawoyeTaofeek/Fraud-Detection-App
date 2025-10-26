from main import MenuItem
from constant import ingredients

class Menu:
    def __init__(self):
        self.menu = [
            MenuItem(name="latte", cost=2.5, water=200, milk=150, coffee=24),
            MenuItem(name="espresso", cost=1.5, water=50, milk=0, coffee=18),
            MenuItem(name="cappuccino", cost=3.0, water=250, milk=50, coffee=24)
        ]
        
    def get_items(self):
        options = ""
        for item in self.menu:
            if item.name != "cappucino":
              options += f"{item.name}/"
            else: 
                options += f"{item.name}"
        return options
    
    def find_drink(self, order_name):
        for item in self.menu:
            if item.name == order_name:
                return item
        print(f"Sorry the {order_name} is not available")
        
    def report(self):
        for key, value in ingredients.items():
            print(f"{key}: {value}")
        
    
        
        
class MoneyMachine:        
    def enter_coins(self):
        nickel = float(input("How many nickels do you have?")) * 0.05
        dime = float(input("How many dimes do you have?")) * 0.10
        quarter = float(input("How many quarters do you have?")) * 0.25
        penny = float(input("Ho many pennies do you have?")) * 0.01
        
        return nickel + dime + quarter + penny
    
    def money_increase(self):
        ingredients['money'] += round(self.enter_coins(), 2)
        return ingredients['money']

        



        
    
        

