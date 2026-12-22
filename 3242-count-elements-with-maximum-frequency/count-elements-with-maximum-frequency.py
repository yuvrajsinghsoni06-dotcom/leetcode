class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        coll = {}
        for num in nums:
            coll[num] = coll.get(num, 0) + 1

        max_freq = max(coll.values())
        return sum(freq for freq in coll.values() if freq == max_freq)