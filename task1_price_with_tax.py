TAX_RATE = 0.17


def calculate_price_with_tax(unit_price, quantity):
    subtotal = unit_price * quantity
    return subtotal + subtotal * TAX_RATE


if __name__ == "__main__":
    assert calculate_price_with_tax(100, 2) == 234.0
    assert calculate_price_with_tax(0, 5) == 0.0
    assert calculate_price_with_tax(50, 1) == 58.5
    print("Tests still pass after refactoring")