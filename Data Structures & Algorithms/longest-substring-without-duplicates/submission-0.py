class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0
        se= set()
        best = 0
        for R in range(len(s)):
            while s[R] in se:
                se.remove(s[L])
                L+=1
            se.add(s[R])
            best = max(best, (R - L+1))
        return best
  
            
        