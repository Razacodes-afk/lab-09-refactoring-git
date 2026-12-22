def shipping_cost(city):
    if city == "Peshawar":
        return 100
    elif city == "Lahore":
        return 250
    elif city == "Karachi":
        return 300
    else:
        return 400


if __name__ == "__main__":
    assert shipping_cost("Peshawar") == 100
    assert shipping_cost("Lahore") == 250
    assert shipping_cost("Karachi") == 300
    assert shipping_cost("Quetta") == 400
    print("Safety-net tests passed")