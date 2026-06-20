#part a - checking the mutable default argument issue

def add_item(item, cart=[]):
    cart.append(item)
    return cart
print("part a")
print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", cart=["bread"]))
print(add_item("eggs"))

#part b - corrected version

def add_item_fixed(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart
print("\npart b")
print(add_item_fixed("apple"))
print(add_item_fixed("banana"))

#part c - shopping cart program

def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }

def add_to_cart(cart, name, price, qty=1):
    item = {
        "name": name,
        "price": price,
        "qty": qty
    }
    cart["items"].append(item)

def update_price(price_tuple, new_price):
    try:
        price_tuple[0] = new_price
    except TypeError:
        print("\nerror: tuples are immutable and cannot be modified.")

def calculate_total(cart):
    total = 0
    for item in cart["items"]:
        total += item["price"] * item["qty"]
    total = total - (total * cart["discount"] / 100)
    return total

def main():

    # create two shopping carts

    cart1 = create_cart("alice", 10)
    cart2 = create_cart("bob")

    # add items to the first cart

    add_to_cart(cart1, "laptop", 50000)
    add_to_cart(cart1, "mouse", 800, 2)

    # add items to the second cart

    add_to_cart(cart2, "keyboard", 1500)
    add_to_cart(cart2, "headphones", 2500)

    # display both carts

    print("\ncustomer 1 cart")
    print(cart1)
    print("total:", calculate_total(cart1))

    print("\ncustomer 2 cart")
    print(cart2)
    print("total:", calculate_total(cart2))

    # try changing a tuple

    price = (1000,)
    update_price(price, 1200)
if __name__ == "__main__":
    main()