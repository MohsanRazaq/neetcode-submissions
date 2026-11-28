from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]

        def rob_linear(houses: List[int]) -> int:
            prev2 = 0
            prev1 = 0
            for amount in houses:
                current = max(prev1, prev2 + amount)
                prev2 = prev1
                prev1 = current
            return prev1

        return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))