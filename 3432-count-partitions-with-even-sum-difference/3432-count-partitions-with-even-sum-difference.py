class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        c = 0
        for i in range(len(nums) - 1):
            x = sum(nums[:i]) - sum(nums[i:])
            if x % 2 == 0:
                c += 1
        return c