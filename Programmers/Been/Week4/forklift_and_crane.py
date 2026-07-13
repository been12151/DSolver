from collections import deque

def solution(storage, requests):
    n = len(storage)
    m = len(storage[0])

    grid = []
    top_row = []
    for j in range(m + 2):
        top_row.append('.')
    grid.append(top_row)

    for row in storage:
        new_row = ['.']
        for ch in row:
            new_row.append(ch)
        new_row.append('.')
        grid.append(new_row)

    bottom_row = []
    for j in range(m + 2):
        bottom_row.append('.')
    grid.append(bottom_row)

    N = n + 2
    M = m + 2

    for req in requests:
        if len(req) == 2:
            ch = req[0]
            for i in range(N):
                for j in range(M):
                    if grid[i][j] == ch:
                        grid[i][j] = '.'
        else:
            ch = req
            visited = []
            for i in range(N):
                row_v = []
                for j in range(M):
                    row_v.append(False)
                visited.append(row_v)

            q = deque()
            q.append((0, 0))
            visited[0][0] = True
            outside = set()
            outside.add((0, 0))

            while q:
                y, x = q.popleft()
                for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                    ny = y + dy
                    nx = x + dx
                    if 0 <= ny < N and 0 <= nx < M and not visited[ny][nx] and grid[ny][nx] == '.':
                        visited[ny][nx] = True
                        outside.add((ny, nx))
                        q.append((ny, nx))

            to_remove = []
            for i in range(N):
                for j in range(M):
                    if grid[i][j] == ch:
                        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                            ny = i + dy
                            nx = j + dx
                            if (ny, nx) in outside:
                                to_remove.append((i, j))
                                break

            for pos in to_remove:
                i, j = pos
                grid[i][j] = '.'

    count = 0
    for i in range(N):
        for j in range(M):
            if grid[i][j] != '.':
                count += 1

    return count