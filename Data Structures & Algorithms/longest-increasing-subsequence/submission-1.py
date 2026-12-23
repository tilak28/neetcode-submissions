class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        memo = [[-1] * n for _ in range(n)]
        
        def solve(i, p): # i = current index, p = prev index
            # Base case
            if i >= len(nums):
                return 0
            
            if memo[i][p] != -1:
                return memo[i][p]
            
            take, skip = 0, 0

            if p == -1 or nums[p] < nums[i]:
                take = 1 + solve(i + 1, i) # prev_index = i hojayega

            skip = solve(i + 1, p)
            
            best = max(take, skip)
            memo[i][j] = best
            return memo[i][p]
        return solve(0, -1)
