class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        l = [0] * 101
        for x in bulbs:
            l[x] += 1
        ans = []
        for i in range(1, 101):
            if l[i] & 1:
                ans.append(i)
        return ans