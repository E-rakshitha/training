# print(4500) valid
# print('4500rs') valid if it was string
# print('5670$') valid

Pname = "Cisco33"
PID = "R7"
Pcost = 6000.9
Pstatus = True
####intitilaztion

print(f'product name is:{Pname}')
print(f'{Pname} ID is:{PID}')
print(f'{Pname} cost is:{Pcost}')
print(f'{Pname} status is:{Pstatus}')

# multiline string
multiline_str = f'''Product name is: {Pname}
{Pname} ID is: {PID}
{Pname}cost is: {Pcost}
{Pname} status is: {Pstatus}'''
print(multiline_str)


Pname = "Cisco"
ID = 433
vendor = "Kuruba1"
sessionid = 4345
print(f'Product name is: {Pname}')
print(f'ID is: {ID}')
print(f'Vendor is: {vendor}')
print(f'Session ID is: {sessionid}')

# Typecast
#------
n=45
print(type(n))

#convert to float->float()
float(n)

print(type(True),type(False))

print(bool(0),bool(0.0),bool(' '))

print(bool(-1))

#keyboard(<STDIN>)-<--INPUT()---python--print()--->--monitor(STDIN)
# variable =input('user defined prompt')
#return type is str
n = input('enter n value:')
print(n,type(n))

# write python program:
# read a productName ,productid,cost and dispatch status from <STDIN>
#use print()-display product details to monitor.
# note:keep interactive input
productName = input('Enter product name: ')
productID = input('enter product ID: ')
cost = input('enter cost: ')
dispatchStatus = input('enter dispatch status: ')

print(f'Product name is: {productName}')
print(f'Product ID is: {productID}')
print(f'Cost is: {cost}')
print(f'Dispatch status is: {dispatchStatus}')

