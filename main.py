from data import MENU, resources


profit = 0


def check_resources(ingredients):
    for item in ingredients:
        if ingredients[item] > resources[item]:
            print(f"Sorry we don't have enough {item}")
            return False
    return True


def process_amount():
    quarters = int(input("How many quarters?"))
    dimes = int(input("How many dimes?"))
    nickels = int(input("How many nickels?"))
    pennies = int(input("How many pennies?"))
    return quarters*0.25+dimes*0.10+nickels*0.05+pennies*0.01


def is_transaction_success(payment, order_amount):
    global profit
    if payment < order_amount:
        profit -= payment
        print(f"Sorry not enough money.Refunded")
        return False
    else:
        change = round(order_amount-payment, 2)
        profit += (payment-change)
        return True


def make_coffee(order, ingredients):
    for item in ingredients:
        resources[item] -= ingredients[item]
    print(f"Enjoy your {order}")


def main():
    is_on = True
    while is_on:
        choice = input("What do you want?(espresso/latte/cappuccino) ")
        if choice == "off":
            is_on = False
        elif choice == "report":
            print(f"Water:{resources["water"]}")
            print(f"Milk:{resources["milk"]}")
            print(f"Coffee:{resources["coffee"]}")
            print(f"Profit:${profit}")
        else:
            drink = MENU[choice]
            if check_resources(drink["ingredients"]):
                payment = process_amount()
                if is_transaction_success(payment, drink["cost"]):
                    make_coffee(choice, drink["ingredients"])


if __name__ == "__main__":
    main()
