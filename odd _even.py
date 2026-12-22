l=[1,2,3,4,5,6]
odd=[]
even=[]
for i in l:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)
print("Number of Even numbers: " ,len(even))
print("Even Numbers: ",even)
print("Number of Odd numbers: " ,len(odd))
print("Odd Numbers: ",odd)

      
