# Exception Handling
# ----------------------
# 1. Syntax Error - not following python rules
# 2. Logical Error - following python rules - Exception <===

# try:
#   <code-monitoring>
# except <Exception>:
#   <Handle the error>
# else:
#   <there is no error>
# finally:
#   <always running>
# -----------//keywords
print("Test-1")
print("Test-2")
print("Test-3")
var = 120
try:
    print(VAR)
except Exception as eobj:
    print(eobj)
else:
    print(var+100)
finally:
    print(f'Var value is:{var}')
print("Test-4")
print("Test-5")
try:
    fobj = open('invalidFile','r')
except Exception as eobj:
    print(eobj)
else:
    for var in fobj: # generator
        print(var)

print("End of the line")