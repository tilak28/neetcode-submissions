class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        memo = [[None] * n for _ in range(n)]
        def check(i, j):
            if i >= j:
                return True
            if memo[i][j] is not None:
                return memo[i][j]
            if s[i] == s[j]:
                memo[i][j] = check(i + 1, j - 1)
            else:
                memo[i][j] = False
            return memo[i][j]

        count = 0
        for i in range(n):
            for j in range(i, n):
                if check(i, j):
                    count += 1
        return count