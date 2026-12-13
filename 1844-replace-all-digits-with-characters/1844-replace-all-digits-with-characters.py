class Solution:
    def replaceDigits(self, s: str) -> str:
        ns = ""

        for ch in s:
            if ch.isdigit():
                ns += chr(ord(ns[-1]) + int(ch))
            else:
                ns += ch
        
        return ns