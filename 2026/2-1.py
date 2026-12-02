program = open('input/2.txt').read()
colors = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
modulo = len(colors)
step_count = 0

def steps(nxt_color:str):
    if colors[nxt_color] <= colors[actual_color]:
        return len(colors) - (colors[actual_color] - colors[nxt_color])
    return abs(colors[nxt_color] - colors[actual_color])

actual_color = 'r'
for next_color in program:
    step_count += steps(next_color)
    actual_color = next_color
print(step_count)