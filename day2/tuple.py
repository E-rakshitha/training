emp_info = ['Raj','sales','pune',1000]
ename,edpt,eplace,ecost=emp_info

records = ('101,raj,sales,pune,1000','102,amit,marketing,mumbai,2000','103,sita,hr,delhi,1500','104,anil,finance,chennai,2500')
#given tuple
#|->iterate a given tuple
#|->display emp name in titile case
#|->display emp working city in upper case
#|->calculate sum of emp's cost and display total cost at the end
total_cost = 0
for record in records:
    emp_id, emp_name, emp_dept, emp_city, emp_cost = record.split(',')
    print(f'Employee Name: {emp_name.title()}')
    print(f'Employee City: {emp_city.upper()}')
    total_cost += int(emp_cost)
print(f'Total Cost: {total_cost}')

#import <module>
#config_files = <module.fix()
config_files = ('/etc/f1', '/etc/f2','/etc/f3','/etc/f4')
#
#delete 1st index
#append new config c:\\win32\\f1.cfg
#modify 0th index /etc/hosts
config_files = list(config_files)
del config_files[1]
config_files.append('c:\\win32\\f1.cfg')
config_files[0] = '/etc/hosts'
config_files = tuple(config_files)
print(config_files)
  
# List of List  -> [[],[],[],...[]]
# List of Tuple -> [(),(),(),(),...()]

# Tuple of List  ---> ([],[],[])
# Tuple of Tuple  -----------------> ((),(),())
# ----------------// MD
# list []
# tuple ()

infra1 = ['Linux','bash','root','16Gb-RAM','i5']
infra2 = ['OL5','KSH','userA','8Gb-RAM','i3']
infra3 = ['OL6','TCSH','userB','8Gb-RAM','i7']
## Vs
infra = [ infra1,infra2,infra3] # List of List
infra

#---------TASK-------------


# increase OL5 server 16Gb-RAM
# add 550GB SSD to OL6 server
# add new DEB15 Linux server details to an existing infra servers
# ex: ['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD']
# -----------------------------------------------------------
# using infra variable
infra[1][3] = '16Gb-RAM'  # increase OL5 server 16Gb-RAM
infra[2].append('550GB-SSD')  # add 550GB SSD to OL6 server
infra.append(['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD'])  # add new DEB15 Linux server details
print(infra)


#List of tuple
#------------------
# [(),(),()]

infra1 = ('Linux','bash','root','16Gb-RAM','i5')
infra2 = ('OL5','KSH','userA','8Gb-RAM','i3')
infra3 = ('OL6','TCSH','userB','8Gb-RAM','i7')

infra = [infra1,infra2,infra3]
infra

infra.append(('DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD'))