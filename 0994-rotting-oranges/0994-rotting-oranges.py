class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        q = []
        visited = [[False] * len(grid[0]) for i in range(len(grid))]
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append((i, j, 0))
                    visited[i][j] = True
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        ans = 0
        while q:
            x, y, steps = q.pop(0)
            ans = max(ans, steps)
            for dx, dy in directions:
                nx = x + dx
                ny = y + dy
                if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == 1 and not visited[nx][ny]:
                    grid[nx][ny] = 2
                    q.append((nx, ny, steps + 1))
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    ans = -1
        return ans