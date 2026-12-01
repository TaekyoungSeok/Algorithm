def matrixMultiply(A, B):
    result = [[0, 0], [0, 0]]

    for i in range(2):
        for j in range(2):
            for k in range(2):
                result[i][j] += A[i][k] * B[k][j]

    return result

def matrixPower(A, n):
    if n == 0:
        return [[1, 0], [0, 1]]

    if n == 1:
        return A

    A2 = matrixPower(A, n // 2)
    result = matrixMultiply(A2, A2)

    if n % 2 == 1:
        result = matrixMultiply(result, A)

    return result

def fibonacci(n):
    if n == 0:
        return 0

    if n == 1 or n == 2:
        return 1

    X = [[1, 1], [1, 0]]
    Y = matrixPower(X, n - 1)

    return Y[0][0]

if __name__ == "__main__":
    n = 10

    print("피보나치 수:", fibonacci(n))