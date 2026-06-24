n = int(input())
s = input()

if len(s) > n:
    s = s[len(s) - n:]
elif len(s) < n:
    s = "." * (n - len(s)) + s

print(s)
