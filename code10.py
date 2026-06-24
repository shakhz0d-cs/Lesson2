s1 = input()
s2 = input()
s3 = input()

pos = s1.find(s2)

if pos != -1:
    s1 = s1[:pos] + s3 + s1[pos + len(s2):]

print(s1)
