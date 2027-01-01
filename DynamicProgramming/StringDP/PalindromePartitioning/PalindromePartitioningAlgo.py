# Fewest cuts that split the text so that every piece is a palindrome.

def is_palindrome(piece):
    return piece == piece[::-1]

def cuts_recursive(text, i=0):
    if is_palindrome(text[i:]):
        return 0
    # try every palindrome that starts at i as the next piece
    return min(1 + cuts_recursive(text, j)
               for j in range(i + 1, len(text))
               if is_palindrome(text[i:j]))

def cuts_memo(text, i=0, memo=None):
    if memo is None:
        memo = {}
    if i in memo:
        return memo[i]
    if is_palindrome(text[i:]):
        return 0
    best = len(text)
    for j in range(i + 1, len(text)):
        if is_palindrome(text[i:j]):
            best = min(best, 1 + cuts_memo(text, j, memo))
    memo[i] = best
    return best

def cuts_tab(text):
    n = len(text)
    if n == 0:
        return 0
    palindrome = [[False] * n for _ in range(n)]
    cuts = [0] * n  # cuts[end] is the answer for text[0 ... end]
    for end in range(n):
        best = end
        for start in range(end + 1):
            if text[start] == text[end] and (end - start < 2 or palindrome[start + 1][end - 1]):
                palindrome[start][end] = True
                best = 0 if start == 0 else min(best, cuts[start - 1] + 1)
        cuts[end] = best
    return cuts[n - 1]
