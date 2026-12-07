class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()

        res = []
        def fun(pos, cur, target):
            if target == 0:
                res.append(cur.copy())
            if target <= 0 :
                return

            prev = -1
            for i in range(pos, len(nums)):

                if nums[i] == prev:
                    continue

                cur.append(nums[i])
                fun(i + 1, cur, target - nums[i])
                cur.pop()

                prev = nums[i]
        
        fun(0, [], target)
        return res

