# dict - Collection of items - key:value // data
# ----
#  |-> NOT index based
#  |-> mutable
#  |-> dict key must be unique ; value can duplicate
#  |-> {}
#  |-> dictName = {'Key1':Value,'Key2':Value,'Key3':Value}
#                   -----------|------------|------------
#   +-----------------+
#   |  Key   |  Value |
#   +-----------------+
#   |        |        |
#   +--------|--------+
#   |        |        |
#   +-----------------+
#   |        |        |
#   +-----------------+

# os env - dict
# system property data - dict
# webscrabing,online form - dict
# JSON object - dict
emp = {'eid':123,'ename':'Raj','edept':'sales'}
print(type(emp))
print(len(emp))
print(emp['eid'])
print(emp)

for var in emp:
    print(var)

for var in emp:
    print(emp[var])

for key in emp:
  print(f'{key} - {emp[key]}')

for key,value in emp.items():
    print(f'{key} - {value}')


# in html
# Enter a login: <input type="text" name="n1"> ...
# |              _____________
# Enter a login :|____leo_______|
#         ..
#  (Sumit)
#    |---------------------------> {'n1':'leo'}
#                                  ==============

dict = {} # empty dict
print(f'No.of devices:{len(dict)}')

c = 0
while(c < 5):
  K = input('Enter a device ID:')
  dname = input('Enter a device name:')
  if K in dict:
    print(f'Sorry the device {K} is already exists')
    continue
  else:
    dict[K] = dname 
  c = c + 1
print(f'\nNo.of devices:{len(dict)}')
print('List of devices:-')
for key in dict:
  print(f'{key} - {dict[key]}')

  devices = [{'id':'R1','name':'routerA','config':'/etc/f1'},
           {'id':'R2','name':'routerB','config':'/etc/f2'},
           {'id':'R3','name':'routerC','config':'/etc/f3'}]

# Q1. determine the devices type
# Q2. display /etc/f2 file
# Q3. modify  /etc/f3 -> /etc/lib/f3.cfg
# Q4. add new key called device_status - initialize bool value
#

print(type(devices))
print(devices[1]['config'])

# Q3. modify  /etc/f3 -> /etc/lib/f3.cfg
for device in devices:
    if device['config'] == '/etc/f3':
        device['config'] = '/etc/lib/f3.cfg'

# Q4. add new key called device_status - initialize bool value
for device in devices:
    device['device_status'] = False

print(devices)

#[instance-host]
#-os name
#-vm.cfg
#-ip address
#-portNumber

#list of dict
#dict of list

list_of_dict = [{'os':'RHL5','vm_cfg':'/etc/vm1','ip_address':'192.168.1.1','portNumber':22},
                {'os':'RHL6','vm_cfg':'/etc/vm2','ip_address':'192.168.1.2','portNumber':3389},
                {'os':'RHL7','vm_cfg':'/etc/vm3','ip_address':'192.168.1.3','portNumber':22}]
print(list_of_dict)
for instance in list_of_dict:
    print(f"{instance['os']} - {instance['vm_cfg']} - {instance['ip_address']} - {instance['portNumber']}")

dict_of_list = {'instance1':[{'os':'RHL5','vm_cfg':'/etc/vm1','ip_address':'192.168.1.1','portNumber':22}],
                'instance2':[{'os':'RHL6','vm_cfg':'/etc/vm2','ip_address':'192.168.1.2','portNumber':3389}],
                'instance3':[{'os':'RHL7','vm_cfg':'/etc/vm3','ip_address':'192.168.1.3','portNumber':22}]}
print(dict_of_list)

import pprint
pprint.pprint(dict_of_list)
pprint.pprint(list_of_dict)