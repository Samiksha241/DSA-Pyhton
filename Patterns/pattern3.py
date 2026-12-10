n = int(input("Enter the rows of the pattern : "))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j , end = " ")
    print("\n")