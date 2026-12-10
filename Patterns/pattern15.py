n = int(input("Enter the number of rows : "))
alphabet = 65
for i in range(1 , n+1):
    for j in range(0 , n - i + 1):
        print(chr(alphabet+j) , end = " ")
    print("\n")