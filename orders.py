
def add_order(order_list, names, quantities, prices):
    if len(names) >= 2:
        for i in range(len(names)):
            order_list.append((names[i], quantities[i], prices[i]))
    return order_list

def main():
    orders = [
        ("Laptop", 2, 350),
        ("Mouse", 5, 20),
        ("Monitor", 3, 320)
    ]
    
    add_order(
        orders, 
        ["Keyboard", "HDMI Cable", "Desk"], 
        [4, 16, 1], 
        [100, 50, 600]
    )

    high_value_orders = {
        name: quantity * price 
        for name, quantity, price in orders 
        if quantity * price > 500
    }    

    print(high_value_orders)
    print(sum(qty * price for _, qty, price in orders))

if __name__ == "__main__":
    main()

