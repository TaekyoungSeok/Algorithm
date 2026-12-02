def knapsack01(items, W):
    n = len(items)
    B = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        weight, benefit = items[i - 1]

        for w in range(W + 1):
            without = B[i - 1][w]

            if weight > w:
                B[i][w] = without

            else:
                withItem = B[i - 1][w - weight] + benefit
                B[i][w] = max(without, withItem)

    return B[n][W]

def fractionalKnapsack(items, W):
    ordered = sorted(items, key = lambda item: item[1] / item[0], reverse = True)
    remaining = W
    total = 0.0

    for weight, benefit in ordered:
        if remaining == 0:
            break

        taken = min(weight, remaining)
        total += benefit * (taken / weight)
        remaining -= taken

    return total

if __name__ == "__main__":
    items = [(3, 15), (5, 20), (3, 9), (4, 14)]
    W = 10

    print("0/1 배낭의 최대 이익:", knapsack01(items, W))
    print("Fractional 배낭의 최대 이익:", fractionalKnapsack(items, W))