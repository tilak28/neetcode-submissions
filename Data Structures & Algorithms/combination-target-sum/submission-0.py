class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def fun(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return
                
            if i >= len(nums) or total > target:
                return 

            cur.append(nums[i])
            fun(i, cur, total + nums[i])
            
            cur.pop()
            fun(i + 1, cur, total)

        fun(0, [], 0)
        return res
