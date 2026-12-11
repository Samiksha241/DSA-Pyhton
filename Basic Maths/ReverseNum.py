#Reverse a number
num = int(input("Enter a number : "))
rev = 0
original = num
while(num > 0):
    num_digit = num % 10
    rev = rev * 10 + num_digit
    num = num//10
print("Original Number : " , original)
print(f"Reversed Number :  {rev}")