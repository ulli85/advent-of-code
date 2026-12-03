import numpy as np
grid = [list(r) for r in open('input/3.txt').read().splitlines()]
print(np.array(grid))
N = len(grid)
L = N - 1

def within_bounds(r, c):
    return 0 <= r < N and 0 <= c < N

def is_rectagle(r, c, d):
    for nr, nc in [(r, c), (r, c + d), (r + d, c), (r + d, c + d)]:
        if not within_bounds(nr, nc) or grid[nr][nc] != '#':
            return False
    return True

rectagles = 0
for r in range(N):
    for c in range(N):
        for d in range(1, N - max(r, c)):
            if is_rectagle(r, c, d):
                rectagles += 1
print(rectagles)