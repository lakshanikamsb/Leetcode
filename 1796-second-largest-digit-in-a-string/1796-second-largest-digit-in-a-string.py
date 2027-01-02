class Solution:
    def secondHighest(self, s: str) -> int:
        largest = -1
        second = -1
        for i in s:
            if i.isdigit():
                num = int(i)
                if num > largest:
                    second = largest
                    largest = num
                elif num > second and num != largest:
                    second = num
        return second
        