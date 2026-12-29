class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        mac = 0
        L = 0
        for R in range(len(s)):
            count[s[R]] = 1 + count.get(s[R], 0)
            while (R-L + 1) - max(count.values()) > k:
                count[s[L]] -= 1
                L+=1
            else:
                mac = max(mac, (R-L) +1)
        return mac