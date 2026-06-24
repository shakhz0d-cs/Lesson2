c = input()
s = input()

result = ""

for ch in s:
    if ch == c:
        result += ch * 2
    else:
        result += ch

print(result)
