l=[3,1,2,9,6,5]
max=l[0]
min=l[0]
for i in l:
    if i>max:
        max=i
    elif i<min:
        min=i
print(max)
print(min)
