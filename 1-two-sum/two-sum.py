class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        coll = {}
        for i , num in enumerate(nums):
            complementary = target - num
            if complementary in coll:
                return [i,coll[complementary]]
            coll[num] = i
        