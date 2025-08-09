MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
            "milk": 0,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
profit = 0


def is_resource_sufficient(order):
    global resources
    for key in resources:
        if resources[key] >= MENU[order]["ingredients"][key]:
            return True
        else:
            print(f"Sorry There is not enough {key}")
            return False


def process_coins():
    money = int(input("how many quarters?: ")) * 0.25
    money += int(input("how many dimes?: ")) * 0.1
    money += int(input("how many nickles?: ")) * 0.05
    money += int(input("how many pennies?: ")) * 0.52
    return money


def make_coffee(order, money):
    global profit, resources
    profit += MENU[order]["cost"]
    for key in resources:
        resources[key] -= MENU[order]["ingredients"][key]

    print(f"Here is ${round(money - MENU[order]["cost"], 2)} in change.")
    print(f"Here is your {order} ☕️. Enjoy!")


turn_machin_on = True
while turn_machin_on:
    user_want = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if user_want == "off":
        turn_machin_on = False
    elif user_want == "report":
        print(f"{resources["water"]}ml")
        print(f"{resources["milk"]}ml")
        print(f"{resources["coffee"]}mg")
        print(f"{profit}$")
    elif user_want == "espresso" or user_want == "latte" or user_want == "cappuccino":
        if is_resource_sufficient(user_want):
            print("Please insert coins.")
            coins_inserted = process_coins()
            if MENU[user_want]["cost"] <= coins_inserted:
                make_coffee(user_want, coins_inserted)
            else:
                print("Sorry that's not enough money. Money refunded.")

    else:
        print("Order doesn't exist please try an existing order")
