from collections import Counter

def steps(nxt_color:str):
    if colors[nxt_color] <= colors[actual_color]:
        return len(colors) - (colors[actual_color] - colors[nxt_color])
    return abs(colors[nxt_color] - colors[actual_color])

def furthest_color():
    if counter[actual_color] > 0:
        counter[actual_color] -= 1
        return actual_color
    max_steps = 0
    picked_color = None
    for color in colors:
        if steps(color) > max_steps and counter[color] > 0:
            max_steps = steps(color)
            picked_color = color
    if picked_color is not None:
        counter[picked_color] -= 1
    return picked_color

program = list(open('input/2.txt').read())
colors = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
counter = Counter(program)
actual_color = 'r'
step_count = 0

for i in range(len(program)):
    furthest_col = furthest_color()
    step_count += steps(furthest_col)
    actual_color = furthest_col
print(step_count)
