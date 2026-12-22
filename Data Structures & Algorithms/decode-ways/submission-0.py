# RE-MO -> Top - down
class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        memo = [-1] * (n + 1)

        def solve(i):
            
            if i == len(s): #base case
                memo[i] = 1
                return 1 # one valid split
            
            if memo[i] != -1:
                return memo[i]
            
            if s[i] == '0':
                memo[i] = 0 # not possible to split
                return 0
            
            result = solve(i + 1) # ek digit

            if i+1 < n:
                if (s[i] == '1' or s[i] == '2' and s[i+1] <= '6'):
                    result += solve(i + 2) # do digit
            
            memo[i] = result
            return result
        
        return solve(0)