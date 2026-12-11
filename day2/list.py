#list - collection of different types of value
#-----[],index based,slicing,mutable(add/modify/delete)

prod_info = ['Laptop', 5, 1200.50]
print(type(prod_info))
print(len(prod_info))

for var in prod_info:
    print(var)

for var in "hello":
    print(var)


#list is mutable
#to modify an existing item

#listname[oldindex] = update value

#listName.pop(index)->removeValue
#listName.pop()
l = ['D1','D2',140,44.32,True,'D3']
l[1] = 'D2_updated'
print(l)

#listName.pop()->removedValue 
#vs
#del(listName[index])->none
del(l[2])
print(l)

#using pop() to remove an item at a specific index
removed_item = l.pop(1)
print(removed_item)
print(l)
#using pop() without an index removes the last item
removed_item = l.pop()
print(removed_item)
print(l)

##how to add newitem to an existing list

#using append() to add a new item at the end
#1.listname.append(value)->None
#2.listname.insert(index, value)->None

l.append('DEB15')
l.append('OL5')
print(l)

#using insert() to add a new item at a specific index
l.insert(2, 'D2.5')
print(l)
#using extend() to add multiple new items at the end
l.extend(['D6', 'D7'])
print(l)    

#using += to add multiple new items at the end
l += ['D8', 'D9']
print(l)

#using slicing to add multiple new items at a specific index
l[2:2] = ['D2.1', 'D2.2']
print(l)

#Task
#write a python
#create an empty list and display no.of items using len()->0
#use - while loop - limit is 5
#     - read a deviceName from <STDIN>
#     - append/add input deviceName to an existing list 
#dispay no.of items ->5
#using for loop - display list of devices one by one
devices = []
print(len(devices))
count = 0
while count < 5:
    deviceName = input("Enter device name: ")
    devices.append(deviceName)
    count += 1
print(len(devices))
for device in devices:
    print(device)

devices=[]#empty list
print(f'no.of devices:{len(devices)}')

c=0
while(c<5):
    deviceName = input("Enter device name: ")
    devices.append(deviceName)
    c += 1
print(f'no.of devices:{len(devices)}')
print('list of devices:')
for device in devices:
    print(device)


devices = [] # empty list
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  dname = input('Enter a device name:')
  if dname in devices:
    print(f'Sorry the device {dname} is already exists')
    continue
  else:
    devices.append(dname) # add input data to an existing list
  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('List of devices:-')
for var in devices:
  print(var)

#list - collection of different types of value, mutable [], allows duplicates, order is maintained

#tuple - collection of different types of value, immutable(), allows duplicates, order is maintained
####day 3
d= {'k1':'v1','k2':'v2'}

# dictname.get(inputKey) -> Value / None
# -----------------------------------------
print(d.get('K1'))
print(d.get('k1'))

# To add new data to an existing dict
# dictname['newKey'] = value
#  <or>
# dictname.setdefault('newKey',value)
d
d.setdefault('K3','V3')
print(d)

for var in d:
  print(var,end=' ') # get list of keys

# <or>
# dictname.keys() -> list of keys
d.keys()

for var in d.keys():
   print(var,end='')


for var in d:
  print(var,end=' ') # get list of keys

# <or>
# dictname.keys() -> list of keys
d.keys()

print(d.values())
print(d.items())
#d.pop(inputKey) ->removedValue