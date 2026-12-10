n = int(input("Enter the number of rows : "))
for i in range(1 , n+1):
    alphabet = 65
    for j in range(0 , i):
        print(chr(alphabet+n-i+j) , end = " ")
    print()