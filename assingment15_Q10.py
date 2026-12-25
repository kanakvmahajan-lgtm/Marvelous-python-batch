numbers = [1, 2, 3, 4, 5, 6, 8]
result = len(list(filter(lambda n: n % 2 == 0, numbers)))
print(result)