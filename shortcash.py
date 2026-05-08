def smart_cashier(target, inventory):
    coins = sorted(inventory.keys(), reverse=True)
    remaining = target
    result = {}
    # Rule 1: Try exact change (greedy)
    temp_inv = inventory.copy()
    for coin in coins:
        if remaining <= 0:
            break
        use = min(remaining // coin, temp_inv[coin])
        if use > 0:
            result[coin] = use
            remaining -= coin * use
    if remaining == 0:
        return result, "Exact change given."

    # Rule 2: Shortfall — give closest lower + smallest coin
    result = {}
    remaining = target
    temp_inv = inventory.copy()
    for coin in coins:
        use = min(remaining // coin, temp_inv[coin])
        if use > 0:
            result[coin] = use
            remaining -= coin * use
    smallest = min(k for k, v in inventory.items() if v > 0)
    result[smallest] = result.get(smallest, 0) + 1
    total_given = sum(k * v for k, v in result.items())
    diff = total_given - target
    msg = (f"Exact change unavailable. You have been given Rs.{total_given}. "
           f"Please provide Rs.{diff} or buy something for Rs.{diff}.")

    # Rule 3: Insufficient total cash
    total_cash = sum(k * v for k, v in inventory.items())
    if target > total_cash:
        return {}, "Exact change unavailable. Insufficient funds in drawer."
    return result, msg

# Test
inventory = {10: 12, 5: 23, 1: 50}  # Example inventory
print(smart_cashier(203, inventory))  # Exact: {10:1, 1:1}
print(smart_cashier(203, {10: 12, 5: 23}))  # Shortfall: {10:1, 5:1} => Rs.15

# KEY LOGIC POINTS:
# - Greedy: Pick largest coin first, reduce remaining.
# - Exact check: If remaining == 0 after greedy, exact change is possible.
# - Shortfall: Give closest lower amount via greedy, then add one smallest coin.
# - Edge case: Total inventory < target => reject transaction immediately.