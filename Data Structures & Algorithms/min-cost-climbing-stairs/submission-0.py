class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        one, two = 0, 0
        # +1 because we need to go out of bounce
        for i in range(2, len(cost) + 1):
            temp = min(one + cost[i - 1], two + cost[i - 2])
            two = one
            one = temp
        return one
