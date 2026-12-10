n = int(input("Enter the number of rows : "))
alphabet = 65

for i in range(1 , n+1):
    alphabet = 65
    #space
    for j in range(0 , n-i):
        print(" " , end = " ")
    #alphabet
    for j in range(0 , 2*i-1):
        print(chr(alphabet) , end = " ")
        if j < i - 1:
            alphabet += 1
        else:
            alphabet -= 1
    #space
    for j in range(0 , n-i):
        print(" " , end = " ")
    print("\n")