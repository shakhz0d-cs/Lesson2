c = input()
s1 = input()
s2 = input()

result = ""

for ch in s1:
    if ch == c:
        result += ch + s2
    else:
        result += ch

print(result)
