nums = list(filter(lambda x: str(x) == str(x)[::-1], nums))
print(nums)


names = list(filter(lambda x: x[0].lower() in "aeiou", names))
print(names)


from functools import reduce

result = reduce(lambda x, y: x + y, nums)
print(result)


from functools import reduce

result = reduce(lambda x, y: x * y, nums)
print(result)


result = " ".join(words)
print(result)


from functools import reduce

result = reduce(lambda x, y: x if x > y else y, nums)
print(result)


result = list(zip(names, scores))
print(result)


result = list(zip(months, numbers))
print(result)


result = list(zip(names, ages, groups))
print(result)


result = list(zip(products, prices))
print(result)
