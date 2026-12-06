class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        sumOdd = 0
        sumEven = 0
        for i in range(1, n+n):
            if i %2 == 0:
                sumEven += i
            else:
                sumOdd += i
        while sumEven:
            sumOdd, sumEven = sumEven, sumOdd % sumEven
        return sumOdd