'''
****    0  NO 0F ROWS =7
*   *   1  NO OF COL =5
*   *   2
****    3
*   *   4
*   *   5
****    6
01234
'''
for row in range(7):
    for col in range(5):
        if (col==0) or( col==4 and (row!=0 and row!=3 and row!=6)) or ((row==0 or row==3 or row==6) and (col>0 and col<4)):
            print("*",end="")
        else:
            print(" ",end='')
    print()
            