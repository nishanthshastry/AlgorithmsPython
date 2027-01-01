# Length of the longest sequence of characters that appears, in order, in both strings.

def lcs_recursive(first, second, i=0, j=0):
    if i == len(first) or j == len(second):
        return 0
    if first[i] == second[j]:
        return 1 + lcs_recursive(first, second, i + 1, j + 1)
    return max(lcs_recursive(first, second, i + 1, j), lcs_recursive(first, second, i, j + 1))

def lcs_memo(first, second, i=0, j=0, memo=None):
    if memo is None:
        memo = {}
    if i == len(first) or j == len(second):
        return 0
    if (i, j) in memo:
        return memo[(i, j)]
    if first[i] == second[j]:
        length = 1 + lcs_memo(first, second, i + 1, j + 1, memo)
    else:
        length = max(lcs_memo(first, second, i + 1, j, memo), lcs_memo(first, second, i, j + 1, memo))
    memo[(i, j)] = length
    return length

def lcs_tab(first, second):
    dp = [[0] * (len(second) + 1) for _ in range(len(first) + 1)]
    for i in range(1, len(first) + 1):
        for j in range(1, len(second) + 1):
            if first[i - 1] == second[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[len(first)][len(second)]
