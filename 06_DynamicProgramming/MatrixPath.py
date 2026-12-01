def matrixPath(array):
    n = len(array)
    cost = [[0] * n for _ in range(n)]

    cost[0][0] = array[0][0]

    for i in range(1, n):
        cost[i][0] = array[i][0] + cost[i - 1][0]

    for j in range(1, n):
        cost[0][j] = array[0][j] + cost[0][j - 1]

    for i in range(1, n):
        for j in range(1, n):
            cost[i][j] = array[i][j] + min(cost[i - 1][j], cost[i][j - 1])

    return cost[n - 1][n - 1]

if __name__ == "__main__":
    data = [
        [6, 7, 12, 5],
        [5, 3, 11, 18],
        [7, 17, 3, 3],
        [8, 10, 14, 9]
    ]

    print("최소 경로 비용:", matrixPath(data))