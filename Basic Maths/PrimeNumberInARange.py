n = int(input("enter a number : "))
sum = 0
isprime = 1
for i in range(2,n+1):
    for j in range(2,(i//2)+1):
        if i % j == 0:
            isprime = 0
            break
        else:
            isprime = 1
    if isprime == 1:
        sum += 1
print(sum)