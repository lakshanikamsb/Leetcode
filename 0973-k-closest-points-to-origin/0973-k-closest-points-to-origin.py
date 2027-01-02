import math
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        x1 = 0
        y1 = 0
        a = []
        for i in range(len(points)):
            x2, y2 = points[i]
            b = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            a.append([b, points[i]])
        a.sort()
        return [a[i][1] for i in range(k)]