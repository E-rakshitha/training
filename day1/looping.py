#1. conditional style loop - while
i = 0
while i<5:
    print(f'i value is: {i}')
    i += 1

#break - exit from loop
#continue - ignore the current interation - move to the next step
#----
i = 0
while i<5:
    if i == 3:
        break
    print(f'i value is: {i}')
    i += 1

#task
#---
#write a python program use while loop
# - initialize a pin number (ex: pin = 1234)
# -read a pin number from <STDIN>
#-test with input pin and existing pin ->Break ->Sucess
#
#-if a 3 attempts are failed - pin is blocked

pin = 1257
attempts = 0
while attempts < 3:
    input_pin = int(input('Enter pin number: '))
    if input_pin == pin:
        print('Success')
        break
    else:
        attempts += 1
        print('Incorrect pin')
else:
    print('Pin is blocked')

#2. collection style loop - for
#------
#for variable in collection:
#for in keywords

# given string S = '12345678'
# calculate sum of the S values (or) sum of digits
#-----------
S = '12345678'
sum_digits = 0
for ch in S:
    sum_digits += int(ch)
else:
    print(f'Sum of digits {S}: {sum_digits}')


S = '12345678'
sum_digits = 0
for ch in S:
    sum_digits += int(ch)

print(f'Sum of digits {S}: {sum_digits}')

# using while
S = '12345678'
sum_digits = 0
i = 0
while i < len(S):
    sum_digits += int(S[i])
    i += 1
print(f'Sum of digits {S}: {sum_digits}')



