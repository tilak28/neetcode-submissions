class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        def fun(i, subset):
            if i == len(nums):
                res.append(subset.copy())
                return

            # Include nums[i]
            subset.append(nums[i])
            fun(i + 1, subset)
            subset.pop()

            # Not include nums[i]
            while i + 1 < len(nums) and nums[i + 1] == nums[i]:
                i += 1
            fun(i + 1, subset)
        fun(0, [])
        return res
        

            
