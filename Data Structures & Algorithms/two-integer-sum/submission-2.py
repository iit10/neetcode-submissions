class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        li = {}
        for i, num in enumerate(nums):
            needed = target - num
            if needed in li:
                return[li[needed], i]
            else:
                li[num] = i