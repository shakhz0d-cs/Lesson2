nums = list(map(lambda x: x * 2, nums))
print(nums)


nums = list(map(lambda x: x ** 2, nums))
print(nums)


nums = list(map(lambda x: x + 10, nums))
print(nums)


nums = list(map(str, nums))
print(nums)


names = list(map(str.upper, names))
print(names)


nums = list(filter(lambda x: x % 2 == 0, nums))
print(nums)


nums = list(filter(lambda x: x > 0, nums))
print(nums)


nums = list(filter(lambda x: x > 50, nums))
print(nums)


words = list(filter(lambda x: len(x) > 5, words))
print(words)


nums = list(filter(lambda x: x % 3 == 0, nums))
print(nums)
