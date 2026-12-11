n1 = int(input("Enter first number  : "))
n2 = int(input("Enter second number : "))
num = 0
r = n1*n2
for i in range(1 ,r+1):
    if i % n1 == 0 and i % n2 == 0:
        num = i
        break
print("LCM                 :" , num)