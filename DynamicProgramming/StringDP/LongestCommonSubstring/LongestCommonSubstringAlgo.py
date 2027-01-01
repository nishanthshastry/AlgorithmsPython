# Length of the longest unbroken piece of text that appears in both strings.

def substring_recursive(first, second):
    def run(i, j):
        # length of the matching piece that starts at first[i] and second[j]
        if i == len(first) or j == len(second) or first[i] != second[j]:
            return 0
        return 1 + run(i + 1, j + 1)

    return max((run(i, j) for i in range(len(first)) for j in range(len(second))), default=0)

def substring_memo(first, second):
    memo = {}

    def run(i, j):
        if i == len(first) or j == len(second) or first[i] != second[j]:
            return 0
        if (i, j) not in memo:
            memo[(i, j)] = 1 + run(i + 1, j + 1)
        return memo[(i, j)]

    best = 0
    for i in range(len(first)):
        for j in range(len(second)):
            best = max(best, run(i, j))
    return best

def substring_tab(first, second):
    dp = [[0] * (len(second) + 1) for _ in range(len(first) + 1)]
    best = 0
    for i in range(1, len(first) + 1):
        for j in range(1, len(second) + 1):
            if first[i - 1] == second[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
                best = max(best, dp[i][j])
    return best
