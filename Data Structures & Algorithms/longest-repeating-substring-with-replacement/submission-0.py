class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {x: 0 for x in range(26)}

        l = 0
        r = 0

        A = ord('A')
        counts[ord(s[0]) - A] = 1

        max_len = 0

        while r < len(s):
            lrcr = sum(counts.values()) - max(counts.values())
            # print(l, r, lrcr)
            
            if lrcr <= k:
                max_len = max(r - l + 1, max_len)
                r += 1
                if r < len(s):
                    counts[ord(s[r]) - A] += 1
            else:
                counts[ord(s[l]) - A] -= 1
                l += 1
        
        return max_len