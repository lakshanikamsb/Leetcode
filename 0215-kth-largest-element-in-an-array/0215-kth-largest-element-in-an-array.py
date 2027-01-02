import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        a = []
        for i in nums:
            heapq.heappush(a, i)
            if len(a) > k:
                heapq.heappop(a)
        return a[0]