#Count Odd digits in an integer
num = int(input("Enter a number : "))
odd_count = 0
while(num > 0):
    num_digit = num % 10
    if(num_digit % 2 != 0):
        odd_count += 1
    num = num // 10
print(odd_count)