def matrixChain(p):
    n = len(p) - 1

    # m[i][j]: i번째부터 j번째 행렬까지 곱하는 최소 비용
    # 행렬이 하나인 구간의 비용 m[i][i]는 0
    m = [[0] * (n + 1) for _ in range(n + 1)]

    for r in range(1, n):
        for i in range(1, n - r + 1):
            j = i + r
            m[i][j] = float("inf")

            for k in range(i, j):
                cost = m[i][k] + m[k + 1][j] + p[i - 1] * p[k] * p[j]

                if cost < m[i][j]:
                    m[i][j] = cost

    return m[1][n]

if __name__ == "__main__":
    p = [4, 5, 9, 8, 10, 100, 5]

    print("최소 곱셈 횟수:", matrixChain(p))