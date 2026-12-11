n = int(input("Enter a number : "))
original = n
rev = 0
while n > 0:
    rnum = n % 10
    rev = rev * 10 + rnum
    n = n // 10
print("Original number : " , original)
print("Reversed number : ", rev)
if original == rev:
    print("Palindrom!")
else:
    print("Not Palindrom!")    