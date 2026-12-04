class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = [[]]
        for i in range(len(nums)):
            for j in range(len(ans)):
                ans. append(ans[j] + [nums[i]])
        return ans            