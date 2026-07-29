s=int(input('Enter seconds :'))
h=s//3600
r=s%3600
m=r//60
s=r%60
print(h,"hours",m,"minutes",s,"seconds")