def fibonacci(n, memo):
    if n <= 1:
        return n

    if memo[n] != -1:
        return memo[n]

    memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)

    return memo[n]

if __name__ == "__main__":
    n = 6
    memo = [0, 1] + [-1] * 100

    print("피보나치 수:", fibonacci(n, memo))
    print("계산 결과 저장:", memo[:n + 1])