'''
12345
1234
123
12
1
'''

N = int(input("Enter the value of n = "))
for i in range(1, N + 1):
    for j in range(1, N - i + 1):
        print(j, end='')
    print()
