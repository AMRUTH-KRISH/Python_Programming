l = [1,-2,-3,-5,0,1,2,3,4,5,-10,-11]
pos = []
neg = []
zero = []
for i in l:
    if i > 0:
        pos.append(i)
    elif i < 0:
        neg.append(i)
    else:
        zero.append(i)
print(f"Positive Numbers: {pos}")
print(f"Negative Numbers: {neg}")
print(f"Zeros: {zero}")
