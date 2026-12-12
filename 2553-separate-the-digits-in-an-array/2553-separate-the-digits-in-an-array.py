class Solution:
    def separateDigits(self, nums: list[int]) -> list[int]:
        c = "".join(str(x) for x in nums)
        return list(map(int, c))