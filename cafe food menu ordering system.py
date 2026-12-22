print("""
Condition 1: Both food items are ordered and neither is cancelled.
The user orders the first food item and the second food item.
Later, the user does not cancel either food item.
Output: Display both ordered food items, their total amount, 
and the message: “Thank you for visiting our cafe!”


Condition 2: The first food item is cancelled, but the second is not cancelled.
The user orders the first food item and later cancels it.
The user then orders the second food item and does not cancel it.
Output: Display only the second food item, its price, and the message:
“Thank you for visiting our cafe!”


Condition 3: The first food item is not cancelled,
but the second is cancelled.
The user orders the first food item and does not cancel it.
The user also orders the second food item but later cancels it.
Output: Display only the first food item, its price, and the message:
“Thank you for visiting our cafe!”


Condition 4: Both food items are cancelled.
The user orders the first and second food items but later cancels both of them.
Output: Display the message: “Your ordered food item list is empty.”


Condition 5: The first food item is cancelled, 
and the user does not order the second food item.
The user orders the first food item but later cancels it. 
After that, the user decides not to order the second food item.
""")
import emoji
from colorama import Fore, init # colorama is library and Fore is module and init function
from datetime import datetime

smile_em = emoji.emojize(":grinning_face:") #emojize() is a function,
print(smile_em * 23 + " " + "welcome to my cafe" + " " + smile_em * 23)

dic = {
    "tea": {"price":50, "emoji":"🍵"},
    "coffee": {"price": 100, "emoji": "☕"},
    "cold drink": {"price": 50, "emoji": "🥤"},
    "samosa": {"price": 30, "emoji": "🥟"},
    "chicken butter": {"price": 600, "emoji": "🍗"},
    "chicken biryani": {"price": 250, "emoji": "🍛"},
    "burger": {"price": 30, "emoji": "🍔"},
    "pasta": {"price": 80, "emoji": "🍝"},
    "chilli potato": {"price": 100, "emoji": "🥔"},
    "pastry": {"price": 50, "emoji": "🍰"},
    "chapati": {"price": 60, "emoji": "🫓"},
    "water_bottle": {"price": 50, "emoji": "💧"},
    "momo": {"price": 300, "emoji": "🥟"},
    "cold_drink": {"price": 50, "emoji": "🥤"},
    "apple_flavour_hookah": {"price": 300, "emoji": "💨"}
}

print()
print()

# we are importing and use init() function so that the features of colorama could work properly in terminal
init()
emo = emoji.emojize(":fork_and_knife:")
# It is an attribute (constant) of the Fore class in the Colorama module.
print(Fore.YELLOW + emo * 26 + " " + "cafe menu" + " " + emo * 26)
print()

items = list(dic.items())
per_row = 4

for i in range(0, len(items), per_row):
    row = items[i:i + per_row]

    names = "".join(
        f"{details['emoji']} {name:<18}"
        for name, details in row
    )

    prices = " ".join(
        f"₹{details['price']:<19}"
        for name, details in row
    )

    print(names)
    print(prices)
    print("-" * 100)
    print()

print(emo * 57)
print(Fore.WHITE)

print(Fore.RED+"Please order the food item from cafe menu:")
print(Fore.WHITE)

amount1 = 0
food_items_list = {}

order1 = input("what food item would you like to order from cafe menu = ").lower()

if order1 in dic:
    # using exceptional handling to deal with error so that we could save our program to unbreak
    try:
        items1 = int(input(f"how many quantities of {order1}({dic[order1]['emoji']}) do you want to order = "))
        for i in range(items1):
            amount1 += dic[order1]["price"]

        total_amount1 = amount1
        food_items_list[order1] = {"emoji": dic[order1]["emoji"], "amount1": total_amount1}

    except ValueError:
        print("Invalid Input! (Integer value is acceptable only)")


    cancel_order1 = input("do you want to cancel your order: ( Yes | No ) = ").lower()

    if cancel_order1 == "YES".lower():
        if order1 in food_items_list:
            food_items_list.pop(order1)
            amount1 = amount1 - dic[order1]["price"] * items1
            print(f"your food_item {order1}\t{dic[order1]['emoji']} has been cancelled from order_list")

        else:
            print("food item not found in data store")
    else:
        print(f"your {order1}\t{dic[order1]['emoji']}has been added into your order")


else:
    print(f"{order1} item is not available yet")

order = input("would you like to order another Food_item : ( Yes | No ) = ").lower()

if order == "yes":

    order2 = input("choose your another food_item from cafe menu = ").lower()
    amount2 = 0
    if order2 in dic:

        try:
            item2 = int(input(f"how many quantities of {order2} {dic[order2]['emoji']} do you want to order = "))
            for i in range(item2):
                amount2 += dic[order2]["price"]

            total_amount2 = amount2
            food_items_list[order2] = {"emoji": dic[order2]["emoji"],
                                      "amount2": total_amount2}
            print(f"second item {order2} has been added into your order list")

        except ValueError:
            print("Invalid Input! (Integer Value is acceptable)")

        total_amount =  total_amount1 + total_amount2 #dic[order1]["price"] + dic[order2]["price"]

        cancel_order = input("do you want to cancel your order: (Yes | No) = ").lower()

        if cancel_order == "Yes".lower():

            if order2 in food_items_list:
                food_items_list.pop(order2)
                amount2 = amount2 - dic[order2]["price"] * item2
                print(f" Your second food item {order2}{dic[order2]['emoji']} has been removed from your food_item_list")

                print()

                if order1 not in food_items_list and order2 not in food_items_list:
                    print("Your Food item list is Empty !(You have cancelled all your items.)")

                elif order1 in food_items_list:
                    print(f" You ordered: {order1}\nYour Total Amount: {amount1}")

                order_time = datetime.now()
                order_time1 = order_time.strftime("%d-%m-%y %H-%M-%S %p")
                if order1 in food_items_list:
                    data_items = f"this is your ordered food item: {order1}{dic[order1]['emoji']}" \
                                 f"order time: {order_time1}"

                    with open("data_store.txt", "w", encoding="utf-8") as file:
                        file.write(data_items)


            else:
                print(f"{order2} is not available in your food_item_list")



# I have given the features to cancel order, so I am checking here
        # if user did not cancel any orders then you add both order in text file handling:-
        else:
            # this code will be executed when user did not cancel any food item from food_item_list then print both first and
            # second ordered food item:
            if order1 in food_items_list and order2 in food_items_list:
                print(f"you ordered {order1}{dic[order1]['emoji']} and {order2}{dic[order2]['emoji']}")
                print(f"your total_amount is {total_amount}")

                print(f"{smile_em * 10}\tthanks to visit our cafe,have a sweet day\t{smile_em * 10}")

                now1 = datetime.now()
                now = now1.strftime("%d-%m-%y %I:%M:%S %p")

                items_date = (
                    f"These are food items: {order1}{dic[order1]['emoji']},{order2}{dic[order2]['emoji']}\n"
                    f"datetime of ordered food_items: {now}"
                )

                with open("data_store.txt", "w", encoding="utf-8") as f:
                    f.write(items_date)
            # this code will be executed when user ordered first food item.
            # but later he canceled then will print only second food item.


            else:
                print(f"you ordered {order2}{dic[order2]['emoji']}\nyour total amount:{amount2}")
                print(f"{smile_em * 15}\tThanks to visit our cafe, Have a sweet day\t{smile_em * 15}")
                # if user cancelled first item then we will store second item in file:-
                now1 = datetime.now()
                now = now1.strftime("%d-%m-%y %I:%M:%S %p")

                items_date = (
                    f"this is food item: {order2}{dic[order2]['emoji']}\n"
                    f"datetime of ordered food_items: {now}"
                )

                with open("data_store.txt", "w", encoding="utf-8") as f:
                    f.write(items_date)
    else:
        print(f"{order2} is not available yet !(Please order food_item from cafe menu)")

# The user ordered the first food item but did not order the second food item.
# Then, we will display only the first food item.
# Before displaying it, we will check whether order1 is present in the food_item_list or not,
# because the user may have cancelled the first food item later.

else:
    if order1 in food_items_list:
        print(f"you ordered: {dic[order1]['emoji']} {order1}\n Your Total amount:{amount1}")
        print(f"{smile_em * 15}\tThanks to visit our Cafe\t{smile_em * 15}")
        order_time = datetime.now()
        order_time1 = order_time.strftime("%d-%m-%y %I:%M:%S %p")

        data = f"This is food item:{order1}{dic[order1]['emoji']}\n"\
               f"this is order time:{order_time1}"

        with open("data_store.txt","w",encoding="utf-8") as f:
            f.write(data)

    else:
        print("You did not order any food_item|(Your food_item_list is empty)")




