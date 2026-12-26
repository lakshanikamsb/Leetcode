class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        l = 0
        for i in range(len(nums)):
            left = sum(nums[:i])
            right = sum(nums[i+1:])
            if left == right:
                return i
            l += 1
        return -1