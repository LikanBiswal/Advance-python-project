products = {
    1: ["Laptop", 50000],
    2: ["Smartphone", 20000],
    3: ["Headphones", 2000],
    4: ["Keyboard", 800],
    5: ["Mouse", 500]
}

cart = {}

def show_products():
    print("\n--- Product Catalog ---")
    print(f"{'ID':<5}{'Product':<15}{'Price':<10}")
    print("-"*30)
    for pid, info in products.items():
        print(f"{pid:<5}{info[0]:<15}{info[1]:<10}")

def add_to_cart():
    show_products()
    pid = int(input("Enter Product ID to add: "))
    if pid in products:
        qty = int(input("Enter quantity: "))
        if pid in cart:
            cart[pid] += qty
        else:
            cart[pid] = qty
        print(f"{products[pid][0]} added to cart.\n")
    else:
        print("Invalid Product ID!\n")

def remove_from_cart():
    if not cart:
        print("Cart is empty!\n")
        return
    view_cart()
    pid = int(input("Enter Product ID to remove: "))
    if pid in cart:
        qty = int(input("Enter quantity to remove: "))
        if qty >= cart[pid]:
            del cart[pid]
            print(f"{products[pid][0]} removed from cart.\n")
        else:
            cart[pid] -= qty
            print(f"{qty} {products[pid][0]} removed from cart.\n")
    else:
        print("Product not in cart!\n")

def view_cart():
    if not cart:
        print("Cart is empty!\n")
        return
    print("\n--- Your Shopping Cart ---")
    print(f"{'Product':<15}{'Quantity':<10}{'Price':<10}{'Total':<10}")
    print("-"*50)
    total_price = 0
    for pid, qty in cart.items():
        name, price = products[pid]
        total = price * qty
        total_price += total
        print(f"{name:<15}{qty:<10}{price:<10}{total:<10}")
    print("-"*50)
    print(f"{'Total Amount':<35}{total_price:<10}")

def checkout():
    if not cart:
        print("Cart is empty!\n")
        return
    view_cart()
    confirm = input("Do you want to proceed to checkout? (yes/no): ").lower()
    if confirm == "yes":
        print("Order placed successfully! Thank you for shopping.\n")
        cart.clear()
    else:
        print("Checkout canceled.\n")

while True:
    print("\n===== ONLINE SHOPPING CART =====")
    print("1. Show Products")
    print("2. Add to Cart")
    print("3. Remove from Cart")
    print("4. View Cart")
    print("5. Checkout")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        show_products()
    elif choice == '2':
        add_to_cart()
    elif choice == '3':
        remove_from_cart()
    elif choice == '4':
        view_cart()
    elif choice == '5':
        checkout()
    elif choice == '6':
        print("Thank you for visiting our store!")
        break
    else:
        print("Invalid choice! Try again.")