class Solution:
    def sumIndicesWithKSetBits(self, nums: List[int], k: int) -> int:
        c = 0
        for i in range(len(nums)):
            if bin(i)[2:].count('1') == k:
                c += nums[i]
        return c