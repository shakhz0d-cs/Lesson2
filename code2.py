nums = list(map(lambda x: x ** 3, nums))
print(nums)


nums = list(map(lambda x: x % 10, nums))
print(nums)

names = list(map(len, names))
print(names)


nums = list(map(lambda x: "Juft" if x % 2 == 0 else "Toq", nums))
print(nums)


sentence = list(map(lambda x: x.capitalize(), sentence.split()))
print(sentence)


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

nums = list(filter(is_prime, nums))
print(nums)



def digit_sum(n):
    return sum(int(i) for i in str(abs(n)))

nums = list(filter(lambda x: digit_sum(x) > 10, nums))
print(nums)


words = list(filter(lambda x: x == x[::-1], words))
print(words)


