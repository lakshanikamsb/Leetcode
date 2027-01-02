class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        largest = float('-inf')
        second = float('-inf')
        third = float('-inf')
        for i in nums:
            if i > largest:
                third = second
                second = largest
                largest = i
            elif i > second and i != largest:
                third = second
                second = i
            elif i > third and i != second and i != largest:
                third = i
        if third == float('-inf'):
            return largest
        return third