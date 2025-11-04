
#G          M
# O       A
#   U    H
#      T
#   U    H
# O       A
#G          M
name=input("enter the name")
L=len(name)
spaces=L-2
S=0
check_point=False

if L%2==0:
      print("ERROR NAME SHOULD BE IN ODD LENGTH ONLY!!!!!")
else:
      for i in range(0,L):
             if L//2==i:
                    print(" "*i+name[i])
                    check_point=True
                    spaces=1
             else:
                  if not check_point:
                        print(" "*S+name[i]+" "*spaces+name[L-i-1])
                        S+=1
                        spaces-=2
                        
                  else:
                        S-=1
                        print(" "*S+name[L-i-1]+" "*spaces+name[i])
                        spaces+=2
                        