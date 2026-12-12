class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        q = []
        dist = [[0] * len(mat[0]) for i in range(len(mat))]
        for i in range(len(mat)):
            for j in range(len(mat[0])):
                if mat[i][j] == 0:
                    q.append((i, j))
                else:
                    dist[i][j] = -1
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        while q:
            x, y = q.pop(0)
            for dx, dy in directions:
                nx = x + dx
                ny = y + dy
                if 0 <= nx < len(mat) and 0 <= ny < len(mat[0]) and dist[nx][ny] == -1:
                    dist[nx][ny] = dist[x][y] + 1
                    q.append((nx, ny))
        return dist