n = int(input("Enter a number : "))
digits = len(str(n))
original = n 
sum = 0
while n > 0:
    digit = n % 10
    digitPower = digit**digits
    sum += digitPower
    n = n // 10
if original == sum:
    print(f"{original} is an Armstrong Number!")
else:
    print(f"{original} is not an Armstrong Number!")
