class Solution:
    def arithmeticTriplets(self, nums: List[int], diff: int) -> int:
        c = 0
        s = set(nums)

        for num in s:
            if num + diff in s and num + 2 * diff in s:
                c += 1
        
        return c