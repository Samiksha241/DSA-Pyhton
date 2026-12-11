n = int(input("Enter a number : "))
numlist = []
while n > 0:
    newnum = n % 10
    numlist.append(newnum)
    n = n // 10
print(max(numlist))