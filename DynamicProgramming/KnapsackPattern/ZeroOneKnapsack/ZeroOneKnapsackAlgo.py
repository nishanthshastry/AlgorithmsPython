def knapsack_recursive(weights, values, capacity, i=0):
    if i == len(weights):
        return 0
    best = knapsack_recursive(weights, values, capacity, i + 1)
    if weights[i] <= capacity:
        take = values[i] + knapsack_recursive(weights, values, capacity - weights[i], i + 1)
        best = max(best, take)
    return best

def knapsack_memo(weights, values, capacity, i=0, memo=None):
    if memo is None:
        memo = {}
    if i == len(weights):
        return 0
    if (i, capacity) in memo:
        return memo[(i, capacity)]
    best = knapsack_memo(weights, values, capacity, i + 1, memo)
    if weights[i] <= capacity:
        take = values[i] + knapsack_memo(weights, values, capacity - weights[i], i + 1, memo)
        best = max(best, take)
    memo[(i, capacity)] = best
    return best

def knapsack_tab(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        weight, value = weights[i - 1], values[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if weight <= w:
                dp[i][w] = max(dp[i][w], value + dp[i - 1][w - weight])
    return dp[n][capacity]
