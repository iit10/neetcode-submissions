class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        maxcount = 0
        for num in nums:
            if num == 1:
                maxcount +=1
            else:
                maxcount = 0
            if maxcount > count:
                count = maxcount
        return count