#recurssion + memoization
class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        memo = [[None] * n for _ in range(n)]

        def solve(i, j):
            if i >= j:
                return True
            if memo[i][j] is None:
                memo[i][j] = s[i] == s[j] and solve(i + 1, j - 1)
            return memo[i][j]

        n = len(s)
        maxLen = 0
        sp = 0

        for i in range(n):
            for j in range(i, n):
                if j - i + 1 > maxLen and solve(i, j):
                    maxLen = j - i + 1
                    sp = i

        return s[sp:sp + maxLen]