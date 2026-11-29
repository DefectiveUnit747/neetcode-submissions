class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        length = len(nums)
        return [nums[i % length] for i in range(0, 2*length)]