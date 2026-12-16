class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        c = sum(nums)
        l = "".join((str(x) for x in nums))
        c -= sum(int(ch) for ch in l)
        return abs(c)