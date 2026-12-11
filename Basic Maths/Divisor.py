n = int(input("Enter a number : "))
divisorList = []
for i in range(1,n+1):
    if n % i == 0:
        divisorList.append(i)
print(divisorList)