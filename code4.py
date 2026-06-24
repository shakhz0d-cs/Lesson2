c = input()
s1 = input()
s2 = input()

result = ""

for ch in s1:
    if ch == c:
        result += s2 + ch
    else:
        result += ch

print(result)
