class Solution:
    def topKFrequent(self, nums : List[int], k : int) -> List[int]:
        groups = {}
        for num in nums:
            if num in groups:
                groups[num] += 1
            else:
                groups[num] = 1

        buckets = []
        for frequency in range(len(nums) + 1):
            buckets.append([])
        for num in groups:
            frequency = groups[num]
            buckets[frequency].append(num)
        result = []
        for frequency in range(len(nums), 0, -1):
            for num in buckets[frequency]:
                result.append(num)
                if len(result) == k:
                    return result