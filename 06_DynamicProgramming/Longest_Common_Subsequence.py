def buildLcsTable(X, Y):
    m = len(X)
    n = len(Y)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1

            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp

def lcsLeft(X, Y):
    dp = buildLcsTable(X, Y)
    i = len(X)
    j = len(Y)

    index = dp[i][j]
    lcs = [""] * index

    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            lcs[index - 1] = X[i - 1]
            index -= 1
            i -= 1
            j -= 1

        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1

        else:
            j -= 1

    return "".join(lcs)

def lcsUp(X, Y):
    dp = buildLcsTable(X, Y)
    i = len(X)
    j = len(Y)

    index = dp[i][j]
    lcs = [""] * index

    while i > 0 and j > 0:
        if X[i - 1] == Y[j - 1]:
            lcs[index - 1] = X[i - 1]
            index -= 1
            i -= 1
            j -= 1

        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1

        else:
            j -= 1

    return "".join(lcs)

if __name__ == "__main__":
    X = "GOOD MORNING."
    Y = "GUTEN MORGEN."

    print("왼쪽 우선:", lcsLeft(X, Y))
    print("위쪽 우선:", lcsUp(X, Y))