class NumArray:

    def __init__(self, nums: list[int]):
        self.prefixsum = [0] * len(nums)
        self.prefixsum[0] = nums[0]
        for i in range(1,len(nums)):
            self.prefixsum[i] = self.prefixsum[i-1] + nums[i]

    def sumRange(self, left: int, right: int) -> int:
        if left == 0:
            return self.prefixsum[right]
        else:
            return self.prefixsum[right] - self.prefixsum[left-1]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)