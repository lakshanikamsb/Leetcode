class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        freq = {}
        for i in words:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        b = sorted(freq, key = lambda i: (-freq[i], i))
        return b[:k]