l = []
p=[]
size = int(input("Enter the size of list: "))

print("Enter the elements: ")
for i in range(size):
  num = int(input())
  l.append(num)

for i in l:
  if i > 1:
    prime = True
    for j in range(2, i):
      if i % j == 0:
        prime = False
        break
    if prime:
      p.append(i)
print(f"Prime Numbers: {p}")
