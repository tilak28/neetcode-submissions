class Solution:
    def longestPalindrome(self, s: str) -> str:
        def solve(i, j):
            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            return True

        n = len(s)
        maxLen = 0
        sp = 0

        for i in range(n):
            for j in range(i, n):
                if j - i + 1 > maxLen and solve(i, j):
                    maxLen = j - i + 1
                    sp = i

        return s[sp:sp + maxLen]