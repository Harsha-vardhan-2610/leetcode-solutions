class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        hi = {}

        for i in range(len(nums)):
            hi[nums[i]] = hi.get(nums[i], 0) + 1

            if hi[nums[i]] > 1:
                return nums[i]

        return 0