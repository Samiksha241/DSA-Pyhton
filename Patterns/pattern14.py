n = int(input("Enter the number of rows : "))
alphabet = 65
for i in range(1,n+1):
    for j in range(0 , i):
        print(chr(65+j) , end = " ")
        alphabet += 1
    print("\n")