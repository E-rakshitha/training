# Task-1
# ----------
# 1. Create an empty dict
# 2. read a networks.cfg file - read line by line
#     split each line into multiple values based on =
#     initialize splitted values to dict(Key:value)
# 3. display - dict key:value
# 4. update:
#       onboot=true
#       botoproto=static
#    add:
#      IPADDR=10.20.30.40
#      PREFIX=24
#      DOMAIN=example.com
#      DNS1=122.344.55.55
#      DNS2=333.444.23.44
# 5. display - updated dict
# 6. create a new network config file(ex: new_networks.cfg)
# 7. write updated dict data -> new_networks.cfg file
#                                (INI format) onboot=true
#-------------------------------------------------------------------------
network_cfg = 'C:\\Users\\Admin\\Documents\\training\\day3\\networks.cfg'
new_network_cfg = 'C:\\Users\\Admin\\Documents\\training\\day3\\new_networks.cfg'
network_dict = {}

# Display the dictionary
for key, value in network_dict.items():
    print(f"{key}: {value}")

# Update the dictionary
#update
network_dict['onboot'] = 'true'
network_dict['bootproto'] = 'static'
#add
network_dict['IPADDR'] = '10.20.30.40'
network_dict['PREFIX'] = '24'
network_dict['DOMAIN'] = 'example.com'
network_dict['DNS1'] = '122.344.55.55'
network_dict['DNS2'] = '333.444.23.44'

# display the updated dictionary
print("\nUpdated network configuration:")
for key, value in network_dict.items():
    print(f"{key}: {value}")

# Write the updated dictionary to the new network config file
with open(new_network_cfg, 'w') as f:
    for key, value in network_dict.items():
        f.write(f"{key}={value}\n") 

#create new network config file and write dict data to configFile

def f1():
    networks = {}
    return networks
def f2(networks):
    with open(network_cfg, 'r') as f:
        for line in f:
            line = line.strip()
            if line and '=' in line:
                key, value = line.split('=', 1)
                networks[key.strip()] = value.strip()
def f3(networks):
  for var in networks:
    print(f'{var} - {networks[var]}') # display key-value
def f4(networks):
  networks['onboot'] = 'true'
  networks['bootproto'] = 'static'
  networks['IPADDR'] = '10.20.30.40'
  networks['PREFIX'] = 24
  networks['DOMAIN'] = 'example.com'
  networks['DNS1'] = '122.344.55.55'
  networks['DNS2'] = '333.444.23.44'
  return networks

def f5(networks):
  with open(new_network_cfg, 'w') as f:
    for key, value in networks.items():
      f.write(f"{key}={value}\n") 

def main():
    networks = f1()
    f2(networks)
    f3(networks)
    networks = f4(networks)
    f3(networks)
    f5(networks)

if __name__ == "__main__":
    main()