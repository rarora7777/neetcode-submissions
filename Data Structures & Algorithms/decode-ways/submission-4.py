class Solution:
    def __init__(self):
        self.nd = []

    def numDecodings(self, s: str) -> int:
        self.nd = [-1] * len(s)
        return self._numDecodings(s, 0)

    def _numDecodings(self, s: str, idx: int) -> int:
        # print(idx, s)
        # Base case #1: String is empty
        if not s:
            return 1
        # Base case #2: String starts with zero
        elif s[0] == '0':
            nd = 0
        # Base case #3: String of length 1
        elif len(s) == 1:
            nd = 1
        # Returned memoized value if available
        elif self.nd[idx] >= 0:
            return self.nd[idx]
        else:
            val = int(s[:2])
            if val <= 26:
                nd = self._numDecodings(s[2:], idx+2) + self._numDecodings(s[1:], idx+1)
            else:
                nd = self._numDecodings(s[1:], idx+1)
        self.nd[idx] = nd
        return nd
