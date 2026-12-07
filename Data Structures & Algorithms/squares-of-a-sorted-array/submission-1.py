class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        return sorted([ele **2 for ele in nums])