a = [1,2,3,4,5,6,7,8,9,10,12,11,13,14]
output = []
i = 0
while i < len(a):
    if i % 4 == 2 and i + 1 < len(a):
        output.append([a[i], a[i + 1]])
        i += 2
    else:
        output.append(a[i])
        i += 1
print(output)

