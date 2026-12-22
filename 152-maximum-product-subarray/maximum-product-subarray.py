class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        res = nums[0]
        lit = nums[0]
        too = nums[0]
        for i in range(1,len(nums)):
            curr = nums[i]
            if curr < 0:
                lit , too = too, lit
            lit = min(curr, lit * curr)
            too = max(curr, too * curr)
            res = max(res,too)

        return res

        