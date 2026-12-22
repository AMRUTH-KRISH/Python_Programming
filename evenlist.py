even = []
n = int(input("Enter the number of elements: "))
print("Enter the elements: ")
for i in range(0,n):
    num = int(input())
    if num % 2 == 0:
        even.append(num)
print("Even numbers: ", even)
