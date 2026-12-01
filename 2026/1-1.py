from functools import reduce

numbers = list(map(int, open('input/1.txt').read().splitlines()))
d = dict(zip(numbers, len(numbers) * [0]))
for i in range(len(numbers)):
    d[numbers[i]] = d[numbers[i]] + 1
sorted_data = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))

keys_ = list(sorted_data.keys())[0:3]
r = reduce(lambda result, current: result * current, keys_, 1)

print(r)
