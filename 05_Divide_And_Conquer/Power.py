def powerRecursive(base, exp):
    if exp == 0:
        return 1

    if exp == 1:
        return base

    base2 = powerRecursive(base, exp // 2)

    if exp % 2 == 0:
        return base2 * base2

    else:
        return base2 * base2 * base

def powerIterative(base, exp):
    result = 1

    while exp > 0:
        if exp % 2 == 1:
            result *= base

        base *= base
        exp //= 2

    return result

if __name__ == "__main__":
    base = 2
    exp = 13

    print("재귀 방식:", powerRecursive(base, exp))
    print("반복 방식:", powerIterative(base, exp))