class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        a = [float('inf')] * len(points)
        visited = [False] * len(points)
        a[0] = 0
        for _ in range(len(points)):
            u = -1
            for k in range(len(points)):
                if not visited[k] and (u == -1 or a[k] < a[u]):
                    u = k
            visited[u] = True
            xi, yi = points[u]
            for j in range(len(points)):
                if not visited[j]:
                    xj, yj = points[j]
                    ans = abs(xi - xj) + abs(yi - yj)
                    a[j] = min(ans, a[j])
        return sum(a)