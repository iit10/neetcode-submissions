class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        new = []

        for i in range(len(arr)):
            largest = -1

            for j in range(i + 1, len(arr)):
                if arr[j] > largest:
                    largest = arr[j]
            new.append(largest)

        return new