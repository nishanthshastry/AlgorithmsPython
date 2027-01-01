# Each item can be taken any number of times. Weights must be greater than 0.

def knapsack_recursive(weights, values, capacity, i=0):
    if i == len(weights):
        return 0
    best = knapsack_recursive(weights, values, capacity, i + 1)
    if weights[i] <= capacity:
        # stay on item i, so it can be taken again
        take = values[i] + knapsack_recursive(weights, values, capacity - weights[i], i)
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
        take = values[i] + knapsack_memo(weights, values, capacity - weights[i], i, memo)
        best = max(best, take)
    memo[(i, capacity)] = best
    return best

def knapsack_tab(weights, values, capacity):
    dp = [0] * (capacity + 1)
    for w in range(1, capacity + 1):
        for weight, value in zip(weights, values):
            if weight <= w:
                dp[w] = max(dp[w], value + dp[w - weight])
    return dp[capacity]
