grid = [list(r) for r in open('input/3.txt').read().splitlines()]
N = len(grid)

rectangles = set()
tree_set = set()
trees = []
for r in range(N):
    for c in range(N):
        if grid[r][c] == '#':
            trees.append((r, c))
            tree_set.add((r, c))
rectangle_count = 0

for i, A in enumerate(trees):
    for j in range(0, len(trees)):
        if i == j:
            continue
        B = trees[j]
        v = (B[0] - A[0], B[1] - A[1])
        w = (-v[1], v[0])

        C = (A[0] + w[0], A[1] + w[1])
        D = (B[0] + w[0], B[1] + w[1])

        if C in tree_set and D in tree_set :
            rect = [A, B, C, D]
            rect.sort()
            rect_tuple = tuple(rect)

            if rect_tuple not in rectangles:
                rectangles.add(rect_tuple)
                rectangle_count += 1
print(rectangle_count)
