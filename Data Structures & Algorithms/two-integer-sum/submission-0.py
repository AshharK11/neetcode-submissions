class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        MyHash = {}
        for i in range (len(nums)):
            diff = target - nums[i]
            if diff in MyHash:
                return [MyHash[diff], i]
            MyHash[nums[i]] = i