class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        a = []
        for i in range(len(prices)):
            for j in range(i+1, len(prices)):
                if prices[j] <= prices[i]:
                    a.append(prices[i] - prices[j])
                    break
            else:
                a.append(prices[i])
        return a