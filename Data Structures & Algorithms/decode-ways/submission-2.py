class Solution:
    def __init__(self):
        self.nd = []

    def numDecodings(self, s: str) -> int:
        self.nd = [-1] * len(s)
        return self._numDecodings(s, 0)

    def _numDecodings(self, s: str, idx: int) -> int:
        if self.nd[idx] >= 0:
            return self.nd[idx]
        if not s or s[0] == '0':
            nd = 0
        elif len(s) <= 2:
            val = int(s)
            if val <= 10 or val == 20 or val > 26:
                nd = 1
            else:
                nd = 2
        else:
            val = int(s[:2])
            if val <= 26:
                nd = self._numDecodings(s[1:], idx+1) + self._numDecodings(s[2:], idx+2)
            else:
                nd = self._numDecodings(s[1:], idx+1)
        
        self.nd[idx] = nd
        return nd
