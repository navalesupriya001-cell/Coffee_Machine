from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

should_continue = True
while should_continue:
    choice = input(f"{menu.get_items()}What would you like to order?\n")
    if choice == "report":
        coffee_maker.report()
        money_machine.report()
    elif choice == "off":
        should_continue = False
        print("Okay bye.")
    else:
        item = menu.find_drink(choice)
        if coffee_maker.is_resource_sufficient(item) and money_machine.make_payment(item.cost):
            coffee_maker.make_coffee(item)
            print("\n")