class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        rsum = 0
        for i in range(len(nums)):
            rsum = rsum + nums[i]
            nums[i] = rsum
        return nums