class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0
        setN = set()
        bestC= 0
        for R in range(len(s)):
            while s[R] in setN:
                setN.remove(s[L])
                L +=1
            else:
                setN.add(s[R])
                bestC = max(bestC, (R-L)+1)
        return bestC
                

        