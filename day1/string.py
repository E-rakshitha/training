#python - string
#-------
#str '' <or> ""
#collection of chars
#index based [index] ->singleChar
# supports slicing - range/group of chars
#immutable

from pyexpat import model


s = 'Rakshitha'
print(f'First character: {s[0]}')
print(f'Last character: {s[-1]}')
print(f'Slice [0:4]: {s[0:4]}')
print(f'Slice [4:]: {s[4:]}')
print(f'Slice [:4]: {s[:4]}')
print(f'Slice [-4:]: {s[-4:]}')
print(f'Slice [-3:-1]: {s[-3:-1]}')
print(f'Slice [-5:]: {s[-5:]}')
print(f'Slice [-5:-2]: {s[-5:-2]}')

#string method #-----
#function vs method
#-------     #-------
#|           #|__ object.functioncall - oops
#directcall - procedure call
#string methods are bulit in functions used to work 
#help(str.isdigit)

#help(str.count)

#task
#read a n value from <STDIN>
#test - input n value is numerical string ->type cast to int
#                       ->do sample arithmetic
#                       ->display result
#                         |->NOT numerical strin
#                           |->input string is not number Type
#isdigit()
#-----//method

n = input('Enter a value: ')
if n.isdigit():
    n = int(n)
    print(f'Sample arithmetic result: {n + 10}')
else:
    print('Input string is not a number')


#bytes - python 3.x
#|-> collection of ASII code
#|-> immutable;idex;slicing
#|->b'' vs ''

#v.decode() #convert to str