class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans, temp = [], []

        def fun(i):
            if i >= len(nums):
                ans.append(temp.copy())
                return

            # Yes -> include nums[i]
            temp.append(nums[i])
            fun(i + 1)

            # No -> don't include nums[i]
            temp.pop()
            fun(i + 1)

        fun(0)
        return ans