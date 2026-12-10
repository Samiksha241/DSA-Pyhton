n = int(input("Enter the number of rows : "))
for i in range(1 , n+1):
    #number
    for j in range(0,i):
        print(j+1 , end = " ")
    #space
    for j in range(2*(n-i-1)+2):
        print(" " , end = " ")
    #number
    for j in range(i , 0 , -1):
        print(j, end = " ")
    print("\n")