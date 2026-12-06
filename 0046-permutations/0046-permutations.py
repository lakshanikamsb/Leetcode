class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        a = []
        def solve(b):
            if len(b) == len(nums):
                a.append(b.copy())
                return
            for i in nums:
                if i not in b:
                    b.append(i)
                    solve(b)
                    b.pop()
        solve([])
        return a