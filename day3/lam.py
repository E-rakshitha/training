# Functional programming
# ---------------------------
# 1. lambda
# 2. list comprehension
# 3. iterator,generator
# 4. map,filter <== functionalCode
import math


fyl = lambda a: math.sin(a)
fyl(30)

FZ=lambda a:a.split(':')
FZ('root:x:bin:bash')

L = []
for var in [10,20,30,40,50]:
  if(var >30):
    r = var + 100
    L.append(r)
  else:
    r = var + 500
    L.append(r)
L
# The above loop can be converted to list comprehension as follows:
[var + 100 if var > 30 else var + 500 for var in [10,20,30,40,50]] 


# iterator
# ---------//object
#
s = 'hello' # | h | e | l |l |o |
#             |_________________|
iter(s)
it = iter(s)
next(it)
next(it)
next(it)
next(it)
next(it)      
# next(it) # This will raise StopIteration as there are no more elements in the iterator