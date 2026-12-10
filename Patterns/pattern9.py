n = int(input("Enter the number of rows : "))
for i in range(0 , n):
    #space
    for j in range(0,n-i-1):
        print(" " , end = " ")
    #star
    for j in range(0 , 2*i+1):
        print("*" , end = " ")
    #space
    for j in range(0, n-i-1):
        print(" ", end = " ")
    print("\n")
for i in range(0 , n):
    for j in range(0 , i):
        print(" ", end = " ")
    for j in range (0 , 2*(n-i) - 1):
        print("*" , end = " ")
    for j in range(0 , i):
        print(" " , end = " ")
    print("\n")