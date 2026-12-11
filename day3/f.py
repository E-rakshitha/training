# File Handling
# ---------------
# Keyboard <STDIN> -<-- input()---- python ----- print()-->- Monitor(STDOUT)
#                                -------------
#                                    | read/write
#                                    |
#                                  storage(FILE)

# 1. Read data from <FILE> to python -> Display to monitor (STDOUT)
#
# 2. Read data from <STDIN> -> Python -> Create a newFile
#                                        and write data to FILE
#
# 3. Reading data from <file1> ->python ->create/write data to file2
# --------------------------------------------------------------------

# 1. Read data from <FILE> to python -> Display to monitor (STDOUT)
#
# file_object = open(inputFile,mode)
# file_object.read() -> str <or> file_object.readlines() ->list
# file_object.close()

emp_csv="C:\\Users\\Admin\\Documents\\training\\emp.csv"
d=open(emp_csv,'r')
print(d.read())

app = 'flask-CRM'
version = 1.0
port = 5001
debugMode = True
wobj = open('r1.log','w')
wobj.write('Data-1\n')
wobj.write(f'App {app} version is:{version}\n')
wobj.write(f'{app} running port number:{port}\n')
wobj.write(f'{app} mode is {debugMode}\n')
wobj.write('-'*25)
wobj.close()

# ContextManager
# -----------------
# with
# as
# ------//python keywords

with open('emp.csv','r') as fobj:
  L = fobj.readlines()
  for var in L:
    print(var.strip())

# findstr/grep command demonstration
# --------------
# 1. open and read input file - line by line
# 2. use membership operator - search a pattern
# 3. display matched pattern lines only - if only style
# -------------------
pattern = 'Admin'
with open('emp.csv','r') as fobj:
  for line in fobj:
    if 'sales' in line:
      print(line.strip())
      # display to monitor
      # writing matched contents to file

with open('s1.csv','w') as wobj:
  with open('emp.csv','r') as fobj:
    for var in fobj.readlines():
      if 'sales' in var:
        print(var.strip()) 
        wobj.write(var)


        #function
        #------
        #code block - set of statements/code/instruction
        #code resuable
        #1.function definition
        #------
        #def functionName():
        #   -----
        # def <--keyboard
        #-----
        #2.function call 


