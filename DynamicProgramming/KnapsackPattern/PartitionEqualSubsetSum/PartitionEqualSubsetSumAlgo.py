# Can the numbers be split into two groups with the same sum? Numbers must be non-negative.

def can_partition_recursive(numbers):
    total = sum(numbers)
    if total % 2 != 0:
        return False

    def find(i, target):
        if target == 0:
            return True
        if i == len(numbers):
            return False
        if find(i + 1, target):
            return True
        return numbers[i] <= target and find(i + 1, target - numbers[i])

    return find(0, total // 2)

def can_partition_memo(numbers):
    total = sum(numbers)
    if total % 2 != 0:
        return False
    memo = {}

    def find(i, target):
        if target == 0:
            return True
        if i == len(numbers):
            return False
        if (i, target) in memo:
            return memo[(i, target)]
        found = find(i + 1, target)
        if not found and numbers[i] <= target:
            found = find(i + 1, target - numbers[i])
        memo[(i, target)] = found
        return found

    return find(0, total // 2)

def can_partition_tab(numbers):
    total = sum(numbers)
    if total % 2 != 0:
        return False
    half = total // 2
    dp = [True] + [False] * half
    for number in numbers:
        # right to left, so each number is used only once
        for s in range(half, number - 1, -1):
            if dp[s - number]:
                dp[s] = True
    return dp[half]
