def find_order(order_id, order_history):
    for order in order_history:
        if order['order_id'] == order_id:
            return order
    raise ValueError(f"Order ID {order_id} not found in order history.")


def verify_availability(order, inventory):
    for item in order['products']:
        product_id = item['product_id']
        quantity = item['quantity']

        if product_id not in inventory:
            raise ValueError(f"Product ID {product_id} is not in the inventory.")

        available = inventory[product_id]['quantity']
        if quantity > available:
            raise ValueError(
                f"Insufficient stock for product ID {product_id}: "
                f"requested {quantity}, available {available}."
            )


def get_discount_rate(order, discount_codes):
    discount_code = order['discount_code']
    if discount_code is None:
        return 0.0
    if discount_code not in discount_codes:
        raise ValueError(f"Invalid discount code: {discount_code}.")
    return discount_codes[discount_code]


def process_order(order_id, order_history, inventory, discount_codes):
    try:
        order = find_order(order_id, order_history)
    except ValueError as error:
        print(f"Error processing order {order_id}: {error}")
        return

    try:
        verify_availability(order, inventory)
        discount_rate = get_discount_rate(order, discount_codes)

        subtotal = sum(
            inventory[item['product_id']]['price'] * item['quantity']
            for item in order['products']
        )
        total = subtotal * (1 - discount_rate)

    except ValueError as error:
        print(f"Error processing order {order_id}: {error}")
        order['status'] = 'failed'
        print(f"Order {order_id} processing completed. Current status: failed")
        return

    print(f"Order {order_id} total: ${total:.2f}")
    for item in order['products']:
        inventory[item['product_id']]['quantity'] -= item['quantity']

    if order['discount_code'] is not None:
        del discount_codes[order['discount_code']]

    order['status'] = 'processed'
      print(f"Order {order_id} processing completed. Current status: processed")1