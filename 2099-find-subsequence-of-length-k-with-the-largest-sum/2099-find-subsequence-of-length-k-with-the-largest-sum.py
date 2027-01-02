class Solution:
    def maxSubsequence(self, nums: list[int], k: int) -> list[int]:
        a = sorted(nums, reverse = True)[:k]
        b = []
        for i in nums:
            if i in a:
                b.append(i)
                a.remove(i)
            if len(b) == k:
                break
        return b