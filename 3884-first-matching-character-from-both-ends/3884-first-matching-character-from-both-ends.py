class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        end = len(s) - 1
        start = 0

        while start <= end:
            if s[start] == s[end]:
                return start
            else:
                start += 1
                end -= 1

        return -1