''' 
for n =5

    1      left_s=4   
   121     left_s=3
  12321    left_s=2
 1234321   left_s=1
123454321  left_s=0
'''
n=int(input("enter the value of n  = "))
l=n-1
for i in range(1,n+1): 
   print(" "*l+str(i))
   l-=1