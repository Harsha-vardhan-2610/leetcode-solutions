class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        l = []
        nums.sort()
        n = len(nums)
        for i in range(n // 2):
            l.append((nums[i] + nums[n - i - 1]) / 2)
        return min(l)