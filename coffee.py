from menu import Menu, MoneyMachine
from constant import MENU
from constant import ingredients


class CoffeeMachine:
    def __init__(self):
        self.menu = Menu()
        self.money = MoneyMachine()
        
    def is_sufficient(self, x, y): # x = ingredient requirement, y = amount
        return y >= x
    
    def get_ingredients(self, order_name):
        return {
            "water": MENU[order_name]['ingredients']['water'],
            "milk": MENU[order_name]['ingredients']['milk'],
            "coffee": MENU[order_name]['ingredients']['coffee'],
            "cost": MENU[order_name]['cost']
        }
        
    def check_ingredients(self, ingredients, order_name):
        menu = self.get_ingredients(order_name)
        for item in menu:
            if menu[item] > ingredients[item]:
                return False
            else:
                return True
        
    def make_request(self):
        should_continue = True
        while should_continue:
            request = input(f"What would you like? {self.menu.get_items()}: ")
            if request == "report":
                self.menu.report()
            elif request == "off":
                should_continue = False
            else:
                drink = self.menu.find_drink(request) # A class
                money = self.money.money_increase()
                if self.is_sufficient(drink.cost, money):
                    if self.check_ingredients(ingredients, request):
                        print(ingredients)
                        for item in drink.ingredients:
                            ingredients[item] -= drink.ingredients[item]
                        ingredients['money'] -= drink.cost
                        print(f"Here is your {request}. Enjoy!")
                    else:
                        print(f"Here is your refund: {ingredients['money']}")
                else:
                    print("Insufficient ingredients")
                
                

            
            
            
            
coffe1 = CoffeeMachine()
coffe1.make_request()