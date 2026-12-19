class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        def solve(i):
            if i >= len(nums):
                return 0
            
            if i in memo:
                return memo[i]
            
            steal = nums[i] + solve(i + 2) # steal house(0)
            skip  = solve(i + 1) # skip house(0) and move to house(i + 1)

            memo[i] = max(steal, skip)
            return memo[i]
        return solve(0)