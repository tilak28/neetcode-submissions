class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        def solve(start, end):
            memo = {}

            def fun(i):
                if i > end:
                    return 0
                
                if i in memo:
                    return memo[i]
                steal = nums[i] + fun(i + 2)
                skip = fun(i + 1)
                memo[i] = max(steal, skip)
                return memo[i]
            return fun(start)
        return max(solve(0, n-2), solve(1, n-1))
        



        