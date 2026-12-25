a = []
n = int(input("Enter the number of elements in the list: "))
print("Enter elements: ")
for i in range(n):
    n = int(input())
    a.append(n)

largest = a[0]
for i in a:
    if i > largest:
        largest = i

print(f"Largest: {largest}")

second = None

for i in a:
    if i != largest:
        second = i
        break

for i in a:
    if i > second and i < largest:
        second = i

print(f"Second largest: {second}")

