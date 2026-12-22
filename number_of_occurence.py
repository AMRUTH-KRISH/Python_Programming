l = [1,2,1,2,3,4,5,4,5,6,7,8,6,5,4,3,4,9,8,7,6,5,4,6,7,8]
num = int(input("Enter the number: "))
count = 0
for i in l:
    if i == num:
        count += 1
print(f"Number of occurence of {num} is: {count}")
