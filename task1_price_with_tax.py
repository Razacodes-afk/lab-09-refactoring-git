def f(p, q):
    t = p * q
    t = t + t * 0.17
    return t


if __name__ == "__main__":
    print(f(100, 2), f(0, 5), f(50, 1))
    assert f(100, 2) == 234.0
    assert f(0, 5) == 0.0
    assert f(50, 1) == 58.5
    print("Safety-net tests passed")