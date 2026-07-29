q=int(input("Enter quatity :"))
d=float(input("Enter discount%:"))
p=float(input("Enter value :"))
totalprice=q*p
d=(totalprice*d)/100
totalbill=totalprice-d
print("Total Bill :",totalbill)
