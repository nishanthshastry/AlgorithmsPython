def rob_recursive(houses, i=0):
    if i >= len(houses):
        return 0
    return max(houses[i] + rob_recursive(houses, i + 2), rob_recursive(houses, i + 1))

def rob_memo(houses, i=0, memo=None):
    if memo is None:
        memo = {}
    if i >= len(houses):
        return 0
    if i in memo:
        return memo[i]
    memo[i] = max(houses[i] + rob_memo(houses, i + 2, memo), rob_memo(houses, i + 1, memo))
    return memo[i]

def rob_tab(houses):
    if not houses:
        return 0
    n = len(houses)
    dp = [0] * (n + 1)
    dp[1] = houses[0]
    for i in range(2, n + 1):
        dp[i] = max(dp[i - 1], dp[i - 2] + houses[i - 1])
    return dp[n]
