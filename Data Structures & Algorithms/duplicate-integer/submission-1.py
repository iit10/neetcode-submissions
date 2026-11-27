class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        exists = False
        seen = []
        for num in nums:
            if num in seen:
                exists = True
            else:
                seen.append(num)
        return exists


                