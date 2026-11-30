class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        d = {}
        for i in range(len(key)):
            if key[i] != ' ' and key[i] not in d:
                d[key[i]] = chr(ord('a') + len(d))
        
        s = ""

        for ch in message:
            if ch == ' ':
                s += ' '
            else:
                s += d[ch]
        
        return s