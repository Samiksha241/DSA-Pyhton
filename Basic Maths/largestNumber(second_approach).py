n = int(input("Enter a number : "))
maxNum = 0
while n > 0:
    digit = n % 10
    if maxNum < digit:
        maxNum = digit
    n = n // 10
print(maxNum)
            
    