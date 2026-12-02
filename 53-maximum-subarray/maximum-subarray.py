class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        res = nums[0]
        total = nums[0]
        for i in range(1,len(nums)):
            total = max(total+nums[i],nums[i])
            res = max(res,total)
            if total < 0:
                total = 0
        return res
        