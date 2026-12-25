largest_three = lambda a, b, c: a if (a >= b and a >= c) else (b if b >= c else c)
print(largest_three(14, 9, 21))