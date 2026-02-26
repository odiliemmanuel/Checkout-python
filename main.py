import cart


cart = cart.Cart()

def add_items():
    product = str(input("Enter name of product: "))
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter price: "))

    try:
        cart.add_items(product, quantity, price)
        print("Item added from cart")

    except Exception as error:
        print(error)

    finally:
        display_menu()




def remove_items():
    id = int(input("Enter item ID: "))

    try:
        cart.remove_item_by_id(id)
        print("Item removed from cart")

    except Exception as error:
        print(error)

    finally:
        display_menu()


def exit_app():
    print("Thank you for using this application")


def display_menu():
    menu = """
    WELCOME TO MY CHECKOUT SYSTEM
    1. Add Items
    2. Remove Items
    3. Exit
    """
    print(menu)
    entry = str(input("Kindly, enter any option: "))
    match entry:
        case "1": add_items()
        case "2": remove_items()
        case "3": exit_app()


display_menu()