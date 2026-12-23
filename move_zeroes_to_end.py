#push 0 to the right
N = int(input("Enter the size of the array: "))
arr = []
zero = []
print("Enter array elements: ")
for i in range(N):
    a=int(input())
    if a != 0:
        arr.append(a)
    else:
        zero.append(a)
arr.extend(zero)
print(arr)
