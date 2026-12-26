l = []
k = []

n = int(input("Enter number of elements: "))

print("Enter elements: ")

for i in range(n):
  num = int(input())
  l.append(num)

for i in l:
  if i not in k:
    k.append(i)

print(f"List without duplicates: {k}")
