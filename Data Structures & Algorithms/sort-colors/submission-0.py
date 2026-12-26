class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        k = max(nums)
        count = [0] * (k + 1)
        for i in nums:
            count[i] += 1
        result = []
        for value in range(k+1):
            result.extend([value] * count[value])
        nums[:] = result
