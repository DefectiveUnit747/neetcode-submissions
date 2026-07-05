class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        for element in range(0, len(arr)-1):
            arr[element] = max(arr[element+1:])
        arr[-1] = -1

        return arr