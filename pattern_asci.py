initial_char = 'A'
ascii_code_of_initial_char = ord(initial_char)
no_of_rows = int(input("Give no of rows: "))

for num in range(1, no_of_rows + 1):  # [1, 2, 3, 4]
    output = ""

    for i in range(num):   # num = 1 --> i = [1],   num = 2 --> i = [1, 2],   num = 3 --> i = [1, 2, 3],   num = 4 --> i = [1, 2, 3, 4]
        output = output + chr(ascii_code_of_initial_char+num-1) + " "

    print(output)