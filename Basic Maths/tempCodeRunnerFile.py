n = int(input("Enter a number : "))
sum = 1
number = 2
while number <= n//2:
    if n % number == 0:
        sum = sum + number
        number += 1
if sum == n:
    print(f"{n} is a Perfect Number!")
else:
    print(f"{n} is not a Perfect Number!")