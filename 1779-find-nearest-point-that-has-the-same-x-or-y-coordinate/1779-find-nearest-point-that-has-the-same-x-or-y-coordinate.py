class Solution:
    def nearestValidPoint(self, x: int, y: int, points: list[list[int]]) -> int:
        a = []
        for i in range(len(points)):
            x2, y2 = points[i]
            if x2 == x or y2 == y:
                b = abs(x2 - x) ** 2 + abs(y2 - y) ** 2
                a.append([b, i])
        if not a:
            return -1
        a.sort()
        return a[0][1]