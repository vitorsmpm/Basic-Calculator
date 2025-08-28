#Basic Calculator Project

num_1 = input('Enter the first number: ')
num_2 = input('Enter the second number: ')
operation = input('Select the desired operation: sum | subtraction | multiplication | division')

sum = num_1 + num_2
subt = num_1 - num_2
mult = num_1 * num_2
div = num_1 / num_2

if operation == 'sum':
    print(f'The result is: {sum}')

elif operation == 'subt':
    print(f'The result is: {subt}')

elif operation == 'mult':
    print(f'The result is: {mult}')

elif operation == 'div':
    print(f'The result is: {div}')

else:
    print('The selected operation is not available')