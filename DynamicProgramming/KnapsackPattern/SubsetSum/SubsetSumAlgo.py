# Can some of the numbers add up to the target? Numbers and target must be non-negative.

def subset_sum_recursive(numbers, target, i=0):
    if target == 0:
        return True
    if i == len(numbers):
        return False
    if subset_sum_recursive(numbers, target, i + 1):
        return True
    return numbers[i] <= target and subset_sum_recursive(numbers, target - numbers[i], i + 1)

def subset_sum_memo(numbers, target, i=0, memo=None):
    if memo is None:
        memo = {}
    if target == 0:
        return True
    if i == len(numbers):
        return False
    if (i, target) in memo:
        return memo[(i, target)]
    found = subset_sum_memo(numbers, target, i + 1, memo)
    if not found and numbers[i] <= target:
        found = subset_sum_memo(numbers, target - numbers[i], i + 1, memo)
    memo[(i, target)] = found
    return found

def subset_sum_tab(numbers, target):
    n = len(numbers)
    dp = [[False] * (target + 1) for _ in range(n + 1)]
    for i in range(n + 1):
        dp[i][0] = True
    for i in range(1, n + 1):
        number = numbers[i - 1]
        for s in range(1, target + 1):
            dp[i][s] = dp[i - 1][s]
            if number <= s and dp[i - 1][s - number]:
                dp[i][s] = True
    return dp[n][target]
