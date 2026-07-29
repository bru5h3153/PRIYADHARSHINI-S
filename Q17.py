n=input("Enter a seven digit number :")
odd=0
even=0
for i in n:
    if int(i)%2==0:
        even=even+1
    else:
        odd=odd+1
print("Odd:",odd)
print("Even:",even)