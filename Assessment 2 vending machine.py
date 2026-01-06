menu = {1: "Coke",2: "Sprite",3: "Pepsi",4: "Doritos",5: "Piattos",6: "Lays"}  # items
quantities = {1: 10, 2: 15, 3: 20, 4: 25, 5: 30, 6: 35}  # how many in stock
prices = {1: 5, 2: 10, 3: 15, 4: 20, 5: 25, 6: 30}  # price tags

# suggestion system
suggestions = {
    1: 4,  # Coke -> Doritos
    2: 5,  # Sprite -> Piattos
    3: 6,  # Pepsi -> Lays
    4: 1,  # Doritos -> Coke
    5: 2,  # Piattos -> Sprite
    6: 3   # Lays -> Pepsi
}

def display_menu():
    print("\nVending Machine Menu:")
    for i in menu:
        print(f"{i}. {menu[i]} - ₱{prices[i]} ({quantities[i]} available)")  # item + price + stock

def get_product_choice():
    while True:
        try:
            choice = int(input("Enter the number of the product you want to buy: "))  # user input
            if choice in menu:  # checking if the choice in menu
                return choice  # returns the user input
            else:
                print("Invalid option. Please choose again.")
        except ValueError:
            print("Please enter a valid number.")

def process_purchase(product_id):  # handles the buying process
    if quantities[product_id] <= 0:
        print("Sorry, that item is out of stock.")
        return
    print(f"\nYou selected {menu[product_id]} costing ₱{prices[product_id]}")
    amount = int(input("How many would you like to buy? "))
    if amount > quantities[product_id]:
        print(f"Only {quantities[product_id]} are available.")
        return
    total = amount * prices[product_id]
    print(f"Your total is ₱{total}")
    cash = int(input("Enter payment amount: "))
    if cash < total:
        print("Insufficient funds. Transaction cancelled.")
        return
    change = cash - total
    quantities[product_id] -= amount
    print(f"\nDispensing {amount} {menu[product_id]}...")
    print(f"Your change is ₱{change}")
    print("Thank you for your purchase!")
    suggest_item(product_id)

def suggest_item(product_id):
    suggestion = suggestions.get(product_id)
    if suggestion and quantities[suggestion] > 0:
        print(f"\n💡 Suggestion: Since you bought {menu[product_id]}, you may also like {menu[suggestion]}!")
        response = input("Would you like to buy it? (y/n): ").lower()
        if response == "y":
            process_purchase(suggestion)

def main():
    print("Welcome to the Vending Machine!")
    while True:
        display_menu()
        choice = get_product_choice()
        process_purchase(choice)
        again = input("\nWould you like to buy something else? (y/n): ").lower()
        if again != "y":
            print("Thank you for using the vending machine!")
            break

main()