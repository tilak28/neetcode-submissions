# bottom-up approach
class Solution:
    def rob(self, nums: List[int]) -> int:
        
        if len(nums) == 1:
            return nums[0]
            
        t = [0] * (len(nums) + 1)
        # t[i] = max stolen money till i house
        # t[0]: i = 0 -> no money
        
        # No house -> i = 0
        t[0] = 0

        # 1 house -> i = 1
        t[1] = nums[0]
        
        for i in range(2, len(nums) + 1):
            steal = nums[i - 1] + t[i - 2]
            skip  = t[i - 1]

            t[i] = max(steal, skip)
        return t[len(nums)]