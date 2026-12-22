DEFAULT_RATE = 400
SHIPPING_RATES = {
    "Peshawar": 100,
    "Lahore": 250,
    "Karachi": 300,
}


def shipping_cost(city):
    return SHIPPING_RATES.get(city, DEFAULT_RATE)


if __name__ == "__main__":
    assert shipping_cost("Peshawar") == 100
    assert shipping_cost("Lahore") == 250
    assert shipping_cost("Karachi") == 300
    assert shipping_cost("Quetta") == 400
    print("Tests still pass after refactoring")