l = []
size = int(input("Enter the size of list: "))
print("Enter elements: ")
for i in range(size):
  element = int(input())
  l.append(element)
  
print(f"The List elements are: {l}")

rev = l[::-1]
print(f"Reversed List: {rev}")

l.sort()
print(f"Sorted List: {l}")

print(f"Largest element: {l[-1]}")
print(f"Second Largest element: {l[-2]}")

print(f"Smallest element: {l[0]}")
print(f"Second Smallest element: {l[1]}")

s = sum(l)
print(f"Sum of elements: {s}")
