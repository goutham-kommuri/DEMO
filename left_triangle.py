'''
    * left_s=4
   ** left_s=3
  *** left_s=2
 **** left_s=1
***** left_s=0
'''
n = int(input("enter the value of n ="))
left_s=n-1
for i in range (0,n):
    for j in range (0,left_s-i):
        print(" ",end="")
    for k in range(0,i+1):
        print("*",end="")
    print()
