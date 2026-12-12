class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        if grid[0][0] == 1 or grid[len(grid)-1][len(grid)-1] == 1:
            return -1
        q = []
        visited = [[False] * len(grid[0]) for i in range(len(grid))]
        q.append((0, 0, 1))
        visited[0][0] = True
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
        while q:
            x, y, steps = q.pop(0)
            if x == len(grid) - 1 and y == len(grid) - 1:
                return steps
            for dx, dy in directions:
                nx = x + dx
                ny = y + dy
                if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]) and grid[nx][ny] == 0 and not visited[nx][ny]:
                    visited[nx][ny] = True
                    q.append((nx, ny, steps + 1))
        return -1