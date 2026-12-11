#Arithmetic Operators(input: int,float->int,float)
# + - */ // % **

#string( input: str,int->str)
# + *
a = '40'
b = '20'
print(a + b)  # string concatenation
print(int(a) + int(b))  # convert to int and add
print(a+"RS")
print(type(int(a)+float(b)))  # adding types of int(a) and float(b) will result in an error


#relational operators(input: int,float->bool)
# == != > < >= <=
a = 10
b = 20
print(a == b)
print(a != b)
print(a > b)
print(a < b)
print(a >= b)
print(a <= b)

#logical operators(input: int,float,str->bool)
# and or not - keywords
#--------
#single conditional statement test more than one condition
#------use logical operator
port = 8000
port >3000 and port <9000

server_name = "samsung"
server_name == "samsung" and port > 3000

#membership operator(inputs: collection->bool)
#in
#not in
#"input_pattern_string" in "input_collection"->bool
# |____|
s = '101,rakshi,sales,pune,1000'
'sales' in s

#Any expression/function/method->bool
# use conditiona stmt 
#if only -1
'''
if(condition):
  True block
else:
  False block
'''
if(True):
    print('This is the True block1')
else:
    print('This is the False block')

if(input('')):
    print('yes')
else:
    print('no')

n = input('enter n value:')
if(n):
    print(f'n value is:{n}')
else:
    print(f'sorry your input is empty')

#Task 1
#----
#write a python program:
#->read a port number from <STDIN>
#->test input port number range is 5001-5999
#    ->initialize app name is CRM
#  |__ initialize app name is demoApp
#->display app name based on port number to monitor
port = int(input('Enter port number: '))
if port >= 5001 and port <= 5999:
    app_name = 'CRM'
else:
    app_name = 'demoApp'
print(f'App name to monitor: {app_name} running port number: {port}')

#Task
#write a python program:
# read a login name from <STDIN>
#test - input login user is root <or> admin
#-------------------
#|->read a port Number and initialize app details
#   //previous code 
# - display message your not admin if login user name is not matched

login_user = input('Enter login user name: ')
if login_user == 'root' or login_user == 'admin':
    port = int(input('Enter port number: '))
    if port >= 5001 and port <= 5999:
        app_name = 'CRM'
    else:
        app_name = 'demoApp'
        print(f'App name to monitor: {app_name} running port number: {port}')
else:
    print('sorry your not admin')

#task 
#write a python program
#read a shell name from <STDIN>
#test input shell name is bash-initialize shell profile details
#     ->initialize config filename /etc/bashrc
#test input shell name is ksh - initialize shell profile details /etc/kshrc
#test input shell name is csh - initialize shell profile details /etc/cshrc
#|
#default shell name is /bin/nologin profile file /etc/nologin
#
#display-shell name and profile name
#-------------------
shell_name = input('Enter shell name: ')
if shell_name == 'bash':
    profile_file = '/etc/bashrc'
elif shell_name == 'ksh':
    profile_file = '/etc/kshrc'
elif shell_name == 'csh':
    profile_file = '/etc/cshrc'
else:
    shell_name = '/bin/nologin'
    profile_file = '/etc/nologin'

print(f'Shell name: {shell_name} Profile file: {profile_file}')