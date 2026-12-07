class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        A = ord('A')
        counts = {A + x: 0 for x in range(26)}

        l = 0
        r = 0

        counts[ord(s[0])] = 1
        max_count = 1

        max_len = 0

        while r < len(s):
            lrcr = r - l + 1 - max_count
            # print(l, r, lrcr)
            
            if lrcr <= k:
                max_len = max(r - l + 1, max_len)
                r += 1
                if r < len(s):
                    counts[ord(s[r])] += 1
                    max_count = max(max_count, counts[ord(s[r])])
            else:
                counts[ord(s[l])] -= 1
                l += 1
        
        return max_len