# Fewest single-character edits (insert, delete, replace) that turn first into second.

def edit_recursive(first, second, i=0, j=0):
    if i == len(first):
        return len(second) - j  # insert what is left of second
    if j == len(second):
        return len(first) - i  # delete what is left of first
    if first[i] == second[j]:
        return edit_recursive(first, second, i + 1, j + 1)
    return 1 + min(edit_recursive(first, second, i, j + 1),      # insert
                   edit_recursive(first, second, i + 1, j),      # delete
                   edit_recursive(first, second, i + 1, j + 1))  # replace

def edit_memo(first, second, i=0, j=0, memo=None):
    if memo is None:
        memo = {}
    if i == len(first):
        return len(second) - j
    if j == len(second):
        return len(first) - i
    if (i, j) in memo:
        return memo[(i, j)]
    if first[i] == second[j]:
        distance = edit_memo(first, second, i + 1, j + 1, memo)
    else:
        distance = 1 + min(edit_memo(first, second, i, j + 1, memo),
                           edit_memo(first, second, i + 1, j, memo),
                           edit_memo(first, second, i + 1, j + 1, memo))
    memo[(i, j)] = distance
    return distance

def edit_tab(first, second):
    m, n = len(first), len(second)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if first[i - 1] == second[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i][j - 1], dp[i - 1][j], dp[i - 1][j - 1])
    return dp[m][n]
