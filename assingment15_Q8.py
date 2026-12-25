words = ["cat", "python", "apple", "assignment", "code", "lambda"]
result = list(filter(lambda s: len(s) > 5, words))
print(result)