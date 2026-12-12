class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = [[-1, -1] for _ in range(len(nums))]

        def fun(i, free):
            if i == len(nums):
                return 0

            if dp[i][free] != -1:
                return dp[i][free]

            if free == 0:
                dp[i][free] = fun(i + 1, 1)
                return dp[i][free]

            c1 = nums[i] + fun(i + 1, 0)   # loot karo, next blocked
            c2 = fun(i + 1, 1)             # skip karo, next free

            dp[i][free] = max(c1, c2)
            return dp[i][free]

        return fun(0, 1)