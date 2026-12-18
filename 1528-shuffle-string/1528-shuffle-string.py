class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        d = []
        for i in range(len(s)):
            x = [s[i], indices[i]]
            d.append(x)
        
        l = sorted(d, key = lambda x: x[1])
        return "".join(k for k, v in l)