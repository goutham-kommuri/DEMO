'''
odd number of stars
*
***
*****
'''
rows=int(input("Enter the value to proceed : "))
k=1
for i in range(1,rows+1):
    for j in range (1,k+1):
        print("*",end="")
    k+=2
    print()