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
s = sum(l)
print(f"Sum of elements: {s}")
