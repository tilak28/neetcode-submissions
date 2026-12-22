class Solution:
    def countSubstrings(self, s: str) -> int:
        def check(i, j):
            if i >= j:
                return True
            if s[i] == s[j]:
                return check(i + 1, j - 1)
            return False

        n = len(s)
        count = 0
        for i in range(n):
            for j in range(i, n):
                if check(i, j):
                    count += 1
        return count